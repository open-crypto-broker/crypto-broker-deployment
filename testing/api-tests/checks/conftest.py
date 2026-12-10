"""Fixtures of the API checks: target metadata, server and clients.

Every check takes the 'client' fixture and runs once per client adapter.
Each check module declares its API with 'pytestmark = pytest.mark.api("<api>")'.
"""

from __future__ import annotations

import dataclasses
import shutil
import subprocess
from collections.abc import Callable, Generator, Iterator
from pathlib import Path

import pytest

from harness import REPO_ROOT
from harness.apis import APIS
from harness.clients import CLIENTS, CliClient, ClientError
from harness.report import MATRICES
from harness.server import Server
from harness.targets import ManifestError, Target, load_target

RESULTS_DIR = REPO_ROOT / "tmp" / "api-results"

TARGET = pytest.StashKey[Target]()
# Results of the matrix checks by result type (harness/report.py)
MATRIX_RESULTS = pytest.StashKey[dict[type, list]]()


def pytest_addoption(parser: pytest.Parser) -> None:
    group = parser.getgroup("api-tests")
    group.addoption("--target", default="main", help="target of api-targets.yaml that is tested (default: main)")
    group.addoption("--api", choices=APIS, help="only run the checks of this API")


def pytest_configure(config: pytest.Config) -> None:
    try:
        config.stash[TARGET] = load_target(config.getoption("target"))
    except ManifestError as err:
        raise pytest.UsageError(str(err)) from err
    config.stash[MATRIX_RESULTS] = {}


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    # Run every check once per client; the client is the first part of the test ID, e.g. "js-KAT_SHA256"
    if "client" in metafunc.fixturenames:
        metafunc.parametrize("client", list(CLIENTS), indirect=True)


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    for item in items:
        marker = item.get_closest_marker("api")
        if marker is None or not marker.args or marker.args[0] not in APIS:
            raise pytest.UsageError(f"{item.nodeid}: checks must be marked with pytest.mark.api(<one of {APIS}>)")

    api = config.getoption("api")
    if api:
        selected = [item for item in items if item_api(item) == api]
        deselected = [item for item in items if item_api(item) != api]
        config.hook.pytest_deselected(items=deselected)
        items[:] = selected


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(
    item: pytest.Item, call: pytest.CallInfo[None]
) -> Generator[None, pytest.TestReport, pytest.TestReport]:
    report = yield
    # A failed CLI call means that the API is broken: report the error of the client instead of a traceback,
    # which also becomes the failure message in the JUnit XML
    if call.excinfo is not None and call.excinfo.errisinstance(ClientError):
        report.longrepr = str(call.excinfo.value)
    return report


def pytest_sessionfinish(session: pytest.Session) -> None:
    """Write the Markdown matrices of the matrix checks that ran next to the JUnit XML."""
    results = session.config.stash.get(MATRIX_RESULTS, {})
    for result_type, matrix in MATRICES.items():
        if results.get(result_type):
            target = session.config.stash[TARGET]
            path = RESULTS_DIR / target.name / matrix.file_name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(matrix.render(results[result_type], list(CLIENTS), target.name))


def item_api(item: pytest.Item) -> str:
    return item.get_closest_marker("api").args[0]


@pytest.fixture(scope="session")
def target(pytestconfig: pytest.Config) -> Target:
    return pytestconfig.stash[TARGET]


@pytest.fixture(scope="session", autouse=True)
def target_properties(target: Target, record_testsuite_property: Callable[[str, object], None]) -> None:
    """Record the tested target and revisions as test suite properties of the JUnit XML."""
    record_testsuite_property("target", target.name)
    for repo, ref in target.repos.items():
        record_testsuite_property(f"{repo}.ref", ref)
        record_testsuite_property(f"{repo}.commit", git_commit(REPO_ROOT / f"crypto-broker-{repo}"))


@pytest.fixture(scope="session")
def server(target: Target) -> Iterator[Server]:
    with Server(log_path=RESULTS_DIR / target.name / "server.log") as server:
        yield server


@pytest.fixture
def client(request: pytest.FixtureRequest, target: Target, record_property: Callable[[str, object], None]) -> CliClient:
    """Client adapter of the current parameter; skips APIs the client does not support."""
    adapter_class = CLIENTS[request.param]
    api = item_api(request.node)
    case = request.node.callspec.id.removeprefix(adapter_class.name).removeprefix("-")
    record_property("api", api)
    record_property("client", adapter_class.name)
    record_property("case", case)

    if adapter_class.repo not in target.repos:
        pytest.skip(f"{adapter_class.repo} is not part of target '{target.name}'")
    if api not in adapter_class.supported_apis:
        record_property("unsupported", "true")
        pytest.skip(f"{api} is not supported by the {adapter_class.name} client")

    # Requested here, so that the server is only started when a check runs
    request.getfixturevalue("server")
    adapter = adapter_class()
    if not adapter.path.is_file():
        raise FileNotFoundError(
            f"client executable {adapter.path} not found, build it with 'task build:{adapter.repo}'"
        )
    return adapter


@pytest.fixture(scope="session")
def openssl() -> Callable[..., subprocess.CompletedProcess[str]]:
    """Run OpenSSL, the independent counterpart that checks the results of the broker."""
    executable = shutil.which("openssl")
    if executable is None:
        raise FileNotFoundError("openssl not found")

    def run(*args: str | Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run([executable, *map(str, args)], capture_output=True, text=True)

    return run


@pytest.fixture(scope="session")
def openssl_ml_dsa(openssl: Callable[..., subprocess.CompletedProcess[str]]) -> bool:
    """Whether OpenSSL can verify ML-DSA signatures (from version 3.5 onwards)."""
    return "ML-DSA" in openssl("list", "-signature-algorithms").stdout.upper()


@pytest.fixture
def record_matrix_result(
    pytestconfig: pytest.Config, record_property: Callable[[str, object], None]
) -> Callable[[object], None]:
    """Record the result of a matrix check (a result type of harness/report.py) for its Markdown matrix.

    The result fields also become test case properties of the JUnit XML, e.g. "key_format.outcome".
    """

    def record(result: object) -> None:
        matrix = MATRICES[type(result)]
        pytestconfig.stash[MATRIX_RESULTS].setdefault(type(result), []).append(result)
        for name, value in dataclasses.asdict(result).items():
            record_property(f"{matrix.property_prefix}.{name}", value)

    return record


def git_commit(path: Path) -> str:
    """Return the checked-out commit of a source repo, or an empty string if it is not cloned."""
    if not (path / ".git").exists():
        return ""
    result = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else ""
