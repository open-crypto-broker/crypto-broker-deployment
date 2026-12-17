"""Client adapters: run the API checks through the client CLIs.

The adapters hide the output differences of the CLIs, so that every check is
written once and runs for every client. They turn the CLI output into typed
results with hex strings and the response descriptor as "profile|operation|algorithm".
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from harness import REPO_ROOT
from harness.apis import APIS

# Seconds a single CLI call may take
DEFAULT_TIMEOUT = 30

# Names of the gRPC health serving status enum values, which js-cli prints as numbers
HEALTH_STATUS = {0: "UNKNOWN", 1: "SERVING", 2: "NOT_SERVING", 3: "SERVICE_UNKNOWN"}

# gRPC error status in the error message of go-cli or js-cli
SERVER_ERROR = re.compile(r"rpc error: code = \w+|\b\d+ [A-Z_]+: ")


class ClientError(Exception):
    """A CLI call failed; the message contains the error reported by the client."""

    @property
    def from_server(self) -> bool:
        """Whether the server answered with an error status, instead of the client failing before or after the call.

        go-cli reports a gRPC status as "rpc error: code = <Code> desc = ...", js-cli as "<code> <CODE>: ...".
        """
        return SERVER_ERROR.search(str(self)) is not None


@dataclass(frozen=True)
class HealthResult:
    status: str | None  # name of the serving status, e.g. "SERVING"


@dataclass(frozen=True)
class HashResult:
    hash_value: str | None  # hex
    descriptor: str | None


@dataclass(frozen=True)
class EncryptResult:
    ciphertext: str | None  # hex
    tag: str | None  # hex
    descriptor: str | None


@dataclass(frozen=True)
class DecryptResult:
    plaintext: str | None


@dataclass(frozen=True)
class SignCertificateResult:
    pem: str | None
    descriptor: str | None


@dataclass(frozen=True)
class SignDataResult:
    signature: str | None  # hex, in the requested signature format
    descriptor: str | None


@dataclass(frozen=True)
class VerifyDataResult:
    valid: bool | None


class CliClient:
    """Base class of the adapters: builds the CLI arguments and runs the CLI.

    Both CLIs take the same arguments except for the key files; the subclasses parse their output.
    """

    name: str  # dashboard column
    repo: str  # key in api-targets.yaml
    executable: str  # path relative to the repository root
    supported_apis: frozenset[str]
    ca_key_option: str  # option of the CA key file of sign-certificate
    key_option: str  # option of the key file of sign-data and verify-data

    def __init__(self, root: Path = REPO_ROOT, timeout: float = DEFAULT_TIMEOUT):
        self.root = root
        self.path = root / self.executable
        self.timeout = timeout

    def health(self) -> HealthResult:
        return self._health_result(self._run("health"))

    def hash_data(self, profile: str, data: str, *, output_bytes: int | None = None) -> HashResult:
        args = [f"--profile={profile}"]
        if output_bytes is not None:
            args.append(f"--output-bytes={output_bytes}")
        return self._hash_result(self._run("hash-data", *args, data))

    def encrypt_data(self, profile: str, key: str, nonce: str, aad: str, plaintext: str) -> EncryptResult:
        objects = self._run(
            "encrypt-data",
            f"--profile={profile}",
            f"--keyRaw={key}",
            f"--nonce={nonce}",
            f"--aad={aad}",
            plaintext,
        )
        return self._encrypt_result(objects)

    def decrypt_data(self, profile: str, key: str, nonce: str, aad: str, tag: str, ciphertext: str) -> DecryptResult:
        objects = self._run(
            "decrypt-data",
            f"--profile={profile}",
            f"--keyRaw={key}",
            f"--nonce={nonce}",
            f"--aad={aad}",
            f"--tag={tag}",
            ciphertext,
        )
        return self._decrypt_result(objects)

    def sign_certificate(
        self, profile: str, csr: Path, ca_cert: Path, ca_key: Path, subject: str | None = None
    ) -> SignCertificateResult:
        args = [f"--profile={profile}", f"--csr={csr}", f"--caCert={ca_cert}", f"{self.ca_key_option}={ca_key}"]
        if subject is not None:
            args.append(f"--subject={subject}")
        return self._sign_certificate_result(self._run("sign-certificate", *args))

    def sign_data(self, profile: str, key: Path, data: str, signature_format: str) -> SignDataResult:
        objects = self._run(
            "sign-data",
            f"--profile={profile}",
            f"{self.key_option}={key}",
            f"--signature-format={signature_format}",
            data,
        )
        return self._sign_data_result(objects)

    def verify_data(
        self, profile: str, key: Path, data: str, signature: str, signature_format: str
    ) -> VerifyDataResult:
        objects = self._run(
            "verify-data",
            f"--profile={profile}",
            f"{self.key_option}={key}",
            f"--signature-format={signature_format}",
            data,
            signature,
        )
        return self._verify_data_result(objects)

    def _run(self, command: str, *args: str) -> list[dict]:
        """Run a CLI command and return the JSON objects it printed to stdout.

        The output is printed, so that pytest shows it for a failed check.
        """
        argv = [str(self.path), command, *args]
        print(f"$ {' '.join(argv)}")
        try:
            process = subprocess.run(argv, cwd=self.root, capture_output=True, text=True, timeout=self.timeout)
        except subprocess.TimeoutExpired as err:
            raise ClientError(f"{command} failed: no response within {self.timeout} s") from err
        print(process.stdout, end="")
        print(process.stderr, end="", file=sys.stderr)

        objects = json_lines(process.stdout)
        if process.returncode != 0:
            reason = self._error_message(objects, process.stderr) or f"exit code {process.returncode}"
            raise ClientError(f"{command} failed: {reason}")
        return objects

    def _error_message(self, objects: list[dict], stderr: str) -> str | None:
        raise NotImplementedError

    def _health_result(self, objects: list[dict]) -> HealthResult:
        raise NotImplementedError

    def _hash_result(self, objects: list[dict]) -> HashResult:
        raise NotImplementedError

    def _encrypt_result(self, objects: list[dict]) -> EncryptResult:
        raise NotImplementedError

    def _decrypt_result(self, objects: list[dict]) -> DecryptResult:
        raise NotImplementedError

    def _sign_certificate_result(self, objects: list[dict]) -> SignCertificateResult:
        raise NotImplementedError

    def _sign_data_result(self, objects: list[dict]) -> SignDataResult:
        raise NotImplementedError

    def _verify_data_result(self, objects: list[dict]) -> VerifyDataResult:
        return VerifyDataResult(valid=find_bool(objects, "valid"))


class GoClient(CliClient):
    """go-cli logs JSON lines; the response is nested under "response" or logged as top-level fields."""

    name = "go"
    repo = "cli-go"
    executable = "crypto-broker-cli-go/bin/go-client-cli"
    supported_apis = frozenset(APIS)
    ca_key_option = "--caKey"
    key_option = "--key"

    def _error_message(self, objects: list[dict], stderr: str) -> str | None:
        # go-cli panics with the error on stderr
        panics = [line.removeprefix("panic: ") for line in stderr.splitlines() if line.startswith("panic: ")]
        return panics[-1] if panics else None

    def _health_result(self, objects: list[dict]) -> HealthResult:
        return HealthResult(status=health_status(find(objects, "response", "Status")))

    def _hash_result(self, objects: list[dict]) -> HashResult:
        return HashResult(
            hash_value=find_str(objects, "response", "HashValue", "HashValueHex"),
            descriptor=descriptor(find(objects, "response", "descriptor")),
        )

    def _encrypt_result(self, objects: list[dict]) -> EncryptResult:
        return EncryptResult(
            ciphertext=find_str(objects, "ciphertext"),
            tag=find_str(objects, "tag"),
            descriptor=descriptor(find(objects, "descriptor")),
        )

    def _decrypt_result(self, objects: list[dict]) -> DecryptResult:
        return DecryptResult(plaintext=find_str(objects, "plaintext"))

    def _sign_certificate_result(self, objects: list[dict]) -> SignCertificateResult:
        return SignCertificateResult(
            pem=find_str(objects, "response", "SignedCertificate", "Pem"),
            descriptor=descriptor(find(objects, "response", "descriptor")),
        )

    def _sign_data_result(self, objects: list[dict]) -> SignDataResult:
        return SignDataResult(
            signature=find_str(objects, "signature"),
            descriptor=descriptor(find(objects, "descriptor")),
        )


class JsClient(CliClient):
    """js-cli prints the response as one JSON line; bytes are serialized Node.js Buffers."""

    name = "js"
    repo = "cli-js"
    executable = "crypto-broker-cli-js/bin/js-client-cli"
    supported_apis = frozenset(APIS)
    ca_key_option = "--keyFile"
    key_option = "--keyFile"

    def _error_message(self, objects: list[dict], stderr: str) -> str | None:
        # js-cli logs the error as JSON line on stdout
        errors = [obj.get("message") for obj in objects if obj.get("level") == "error"]
        return errors[-1] if errors else None

    def _health_result(self, objects: list[dict]) -> HealthResult:
        return HealthResult(status=health_status(find(objects, "status")))

    def _hash_result(self, objects: list[dict]) -> HashResult:
        return HashResult(
            hash_value=find_str(objects, "hashValueHex"),
            descriptor=descriptor(find(objects, "descriptor")),
        )

    def _encrypt_result(self, objects: list[dict]) -> EncryptResult:
        return EncryptResult(
            ciphertext=to_hex(find(objects, "ciphertext")),
            tag=to_hex(find(objects, "cipherMetadata", "tag")),
            descriptor=descriptor(find(objects, "descriptor")),
        )

    def _decrypt_result(self, objects: list[dict]) -> DecryptResult:
        plaintext = to_bytes(find(objects, "plaintext"))
        return DecryptResult(plaintext=None if plaintext is None else plaintext.decode(errors="replace"))

    def _sign_certificate_result(self, objects: list[dict]) -> SignCertificateResult:
        return SignCertificateResult(
            pem=find_str(objects, "pem"),
            descriptor=descriptor(find(objects, "descriptor")),
        )

    def _sign_data_result(self, objects: list[dict]) -> SignDataResult:
        return SignDataResult(
            signature=to_hex(find(objects, "signature")),
            descriptor=descriptor(find(objects, "descriptor")),
        )


# Client adapters by name, in the order of the dashboard columns
CLIENTS: dict[str, type[CliClient]] = {client.name: client for client in (GoClient, JsClient)}


def json_lines(output: str) -> list[dict]:
    """Return the JSON objects printed on a single line each.

    Other output, such as the pretty-printed OpenTelemetry spans, is ignored.
    """
    objects = []
    for line in output.splitlines():
        if not line.startswith("{"):
            continue
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            objects.append(value)
    return objects


def find(objects: list[dict], *path: str) -> object | None:
    """Return the value at the key path of the first object that contains it."""
    for obj in objects:
        value: object = obj
        for key in path:
            if not isinstance(value, dict) or key not in value:
                break
            value = value[key]
        else:
            return value
    return None


def find_str(objects: list[dict], *path: str) -> str | None:
    value = find(objects, *path)
    return value if isinstance(value, str) else None


def find_bool(objects: list[dict], *path: str) -> bool | None:
    value = find(objects, *path)
    return value if isinstance(value, bool) else None


def descriptor(value: object) -> str | None:
    """Format a response descriptor as "profile|operation|algorithm"."""
    if not isinstance(value, dict):
        return None
    return f"{value.get('profile')}|{value.get('operation')}|{value.get('algorithm')}"


def health_status(value: object) -> str | None:
    if isinstance(value, int):
        return HEALTH_STATUS.get(value, str(value))
    return value if isinstance(value, str) else None


def to_bytes(value: object) -> bytes | None:
    """Convert a serialized Node.js Buffer ({"type": "Buffer", "data": [...]}) to bytes."""
    if not isinstance(value, dict) or value.get("type") != "Buffer":
        return None
    data = value.get("data")
    if not isinstance(data, list) or not all(isinstance(byte, int) and 0 <= byte <= 255 for byte in data):
        return None
    return bytes(data)


def to_hex(value: object) -> str | None:
    data = to_bytes(value)
    return None if data is None else data.hex()
