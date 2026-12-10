"""Process management of the Crypto Broker server used by the API checks."""

from __future__ import annotations

import os
import subprocess
import time
from pathlib import Path
from typing import IO

from harness import REPO_ROOT

# Socket path, hardcoded in the server
SOCKET = Path("/tmp/open-crypto-broker/crypto-broker-server.sock")
EXECUTABLE = "crypto-broker-server/bin/crypto-broker-server"
# Test profiles, including the KAT profiles of the hash-data checks
PROFILES_DIR = "testing/profiles"


class ServerError(Exception):
    """The server could not be started."""


class Server:
    """Runs the server with the test profiles and writes its output to a log file.

    Only the process started here is stopped again, other server processes are left alone.
    """

    def __init__(self, log_path: Path, root: Path = REPO_ROOT, socket: Path = SOCKET, startup_timeout: float = 10):
        self.log_path = log_path
        self.root = root
        self.socket = socket
        self.startup_timeout = startup_timeout
        self._process: subprocess.Popen[bytes] | None = None
        self._log: IO[bytes] | None = None

    def start(self) -> None:
        executable = self.root / EXECUTABLE
        if not executable.is_file():
            raise ServerError(f"server executable {executable} not found, build it with 'task build:server'")

        # Remove a stale socket of a previous run, so that the readiness check works on the new socket
        self.socket.unlink(missing_ok=True)
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        self._log = self.log_path.open("wb")
        self._process = subprocess.Popen(
            [str(executable)],
            cwd=self.root,
            env={**os.environ, "CRYPTO_BROKER_PROFILES_DIR": str(self.root / PROFILES_DIR)},
            stdout=self._log,
            stderr=subprocess.STDOUT,
        )

        deadline = time.monotonic() + self.startup_timeout
        while not self.socket.is_socket():
            exit_code = self._process.poll()
            if exit_code is not None:
                self.stop()
                raise ServerError(
                    f"server exited with code {exit_code} before creating its socket, see {self.log_path}"
                )
            if time.monotonic() > deadline:
                self.stop()
                raise ServerError(
                    f"server did not create its socket {self.socket} within {self.startup_timeout:g} s, "
                    f"see {self.log_path}"
                )
            time.sleep(0.2)

    def stop(self) -> None:
        if self._process is not None and self._process.poll() is None:
            self._process.terminate()
            try:
                self._process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self._process.kill()
                self._process.wait()
        if self._log is not None:
            self._log.close()
        self._process = None
        self._log = None

    def __enter__(self) -> Server:
        self.start()
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.stop()
