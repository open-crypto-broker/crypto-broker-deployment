"""Unit tests of the targets manifest (api-targets.yaml)."""

import json

import pytest
import yaml

from harness import REPO_ROOT
from harness.targets import REPOS, ManifestError, Target, load_target, load_targets, main, parse_targets


def test_repository_manifest_is_valid():
    targets = load_targets()

    assert targets["main"] == Target(
        name="main",
        description="Tip of the main branches",
        repos={"server": "main", "cli-go": "main", "cli-js": "main"},
    )


def test_repos_match_the_taskfile():
    taskfile = yaml.safe_load((REPO_ROOT / "Taskfile.yaml").read_text())

    assert list(REPOS) == taskfile["vars"]["REPOS"]


def test_clients_are_optional_and_repos_are_ordered():
    targets = parse_targets(
        {
            "targets": {
                "release": {"repos": {"cli-go": "v0.5.0", "server": "v0.5.0"}},
                "server-only": {"description": "Only the server", "repos": {"server": "main"}},
            }
        },
        source="test",
    )

    assert list(targets) == ["release", "server-only"]
    assert list(targets["release"].repos.items()) == [("server", "v0.5.0"), ("cli-go", "v0.5.0")]
    assert targets["release"].description == ""
    assert targets["server-only"].repos == {"server": "main"}


@pytest.mark.parametrize(
    ("data", "message"),
    [
        pytest.param(None, "single key 'targets'", id="empty file"),
        pytest.param({"targets": {}, "other": 1}, "single key 'targets'", id="unknown top-level key"),
        pytest.param({"targets": {}}, "non-empty mapping", id="no targets"),
        pytest.param({"targets": {"Main": {"repos": {"server": "main"}}}}, "lowercase identifier", id="uppercase"),
        pytest.param({"targets": {"main_1": {"repos": {"server": "main"}}}}, "lowercase identifier", id="underscore"),
        pytest.param({"targets": {"1st": {"repos": {"server": "main"}}}}, "lowercase identifier", id="leading digit"),
        pytest.param({"targets": {"main": None}}, "must be a mapping", id="empty target"),
        pytest.param({"targets": {"main": {"repo": {"server": "main"}}}}, "unknown keys: repo", id="unknown key"),
        pytest.param(
            {"targets": {"main": {"description": 1, "repos": {"server": "main"}}}}, "description", id="description"
        ),
        pytest.param({"targets": {"main": {"description": "x"}}}, "'repos' mapping", id="no repos"),
        pytest.param({"targets": {"main": {"repos": {"cli-go": "main"}}}}, "ref for 'server'", id="no server"),
        pytest.param(
            {"targets": {"main": {"repos": {"server": "main", "cli-py": "main"}}}},
            "unknown repos: cli-py",
            id="unknown repo",
        ),
        pytest.param({"targets": {"main": {"repos": {"server": 1.0}}}}, "non-empty string", id="number ref"),
        pytest.param({"targets": {"main": {"repos": {"server": None}}}}, "non-empty string", id="missing ref"),
    ],
)
def test_invalid_manifest(data, message):
    with pytest.raises(ManifestError, match=message) as err:
        parse_targets(data, source="api-targets.yaml")

    assert str(err.value).startswith("api-targets.yaml: ")


def test_unreadable_manifest(tmp_path):
    with pytest.raises(ManifestError, match="No such file"):
        load_targets(tmp_path / "missing.yaml")

    invalid = tmp_path / "invalid.yaml"
    invalid.write_text("targets: [")
    with pytest.raises(ManifestError, match=str(invalid)):
        load_targets(invalid)


def test_unknown_target():
    with pytest.raises(ManifestError, match="unknown target 'nope', known targets: main"):
        load_target("nope")


@pytest.fixture
def manifest(tmp_path):
    path = tmp_path / "api-targets.yaml"
    path.write_text(
        "targets:\n"
        "  main:\n"
        "    repos: {server: main, cli-go: main, cli-js: main}\n"
        "  release:\n"
        "    repos: {cli-js: v0.5.0, server: v0.5.0}\n"
    )
    return path


def test_cli_list(manifest, capsys):
    assert main(["--manifest", str(manifest), "list"]) == 0

    assert json.loads(capsys.readouterr().out) == ["main", "release"]


def test_cli_refs(manifest, capsys):
    assert main(["--manifest", str(manifest), "refs", "release"]) == 0

    assert capsys.readouterr().out == "server:v0.5.0\ncli-js:v0.5.0\n"


def test_cli_error(manifest, capsys):
    assert main(["--manifest", str(manifest), "refs", "nope"]) == 1

    output = capsys.readouterr()
    assert output.out == ""
    assert "error:" in output.err
    assert "unknown target 'nope'" in output.err
