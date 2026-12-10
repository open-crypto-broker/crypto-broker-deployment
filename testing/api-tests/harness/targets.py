"""Loading and validation of the targets manifest (api-targets.yaml).

A target is a combination of source repository versions that is tested together.

Usage (from testing/api-tests):
    python -m harness.targets list           # target names as JSON array
    python -m harness.targets refs <target>  # one "<repo>:<ref>" line per repo
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml

from harness import REPO_ROOT

MANIFEST = REPO_ROOT / "api-targets.yaml"
# Must match the REPOS of the Taskfile (checked by a unit test)
REPOS = ("server", "cli-go", "cli-js")
# Target names are used in file names and job names
TARGET_NAME = re.compile(r"[a-z][a-z0-9-]*")


class ManifestError(Exception):
    """The targets manifest cannot be read or is invalid."""


@dataclass(frozen=True)
class Target:
    name: str
    description: str
    # Ref (branch or tag) per repo, in the order of REPOS; clients not part of the target are missing
    repos: dict[str, str]


def load_targets(path: Path = MANIFEST) -> dict[str, Target]:
    """Read and validate the manifest, returning the targets by name in manifest order."""
    try:
        data = yaml.safe_load(path.read_text())
    except (OSError, yaml.YAMLError) as err:
        raise ManifestError(f"{path}: {err}") from err
    return parse_targets(data, source=str(path))


def load_target(name: str, path: Path = MANIFEST) -> Target:
    targets = load_targets(path)
    if name not in targets:
        raise ManifestError(f"{path}: unknown target '{name}', known targets: {', '.join(targets)}")
    return targets[name]


def parse_targets(data: object, source: str) -> dict[str, Target]:
    def error(message: str) -> ManifestError:
        return ManifestError(f"{source}: {message}")

    if not isinstance(data, dict) or set(data) != {"targets"}:
        raise error("expected a mapping with the single key 'targets'")
    entries = data["targets"]
    if not isinstance(entries, dict) or not entries:
        raise error("'targets' must be a non-empty mapping of target names to targets")

    targets = {}
    for name, entry in entries.items():
        if not isinstance(name, str) or not TARGET_NAME.fullmatch(name):
            raise error(
                f"target name '{name}' must be a lowercase identifier (a-z, 0-9, '-'), "
                "as it is used in file and job names"
            )
        if not isinstance(entry, dict):
            raise error(f"target '{name}' must be a mapping with 'description' and 'repos'")
        unknown_keys = set(entry) - {"description", "repos"}
        if unknown_keys:
            raise error(f"target '{name}' has unknown keys: {', '.join(sorted(map(str, unknown_keys)))}")
        description = entry.get("description", "")
        if not isinstance(description, str):
            raise error(f"description of target '{name}' must be a string")

        repos = entry.get("repos")
        if not isinstance(repos, dict):
            raise error(f"target '{name}' must have a 'repos' mapping of repo names to refs")
        unknown_repos = set(repos) - set(REPOS)
        if unknown_repos:
            raise error(
                f"target '{name}' has unknown repos: {', '.join(sorted(map(str, unknown_repos)))} "
                f"(known repos: {', '.join(REPOS)})"
            )
        if "server" not in repos:
            raise error(f"target '{name}' must list a ref for 'server'")
        for repo, ref in repos.items():
            # Unquoted refs such as 1.0 are parsed as numbers by YAML
            if not isinstance(ref, str) or not ref:
                raise error(f"ref of repo '{repo}' in target '{name}' must be a non-empty string, quote it if needed")

        targets[name] = Target(
            name=name,
            description=description,
            repos={repo: repos[repo] for repo in REPOS if repo in repos},
        )
    return targets


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m harness.targets", description=__doc__.splitlines()[0])
    parser.add_argument("--manifest", type=Path, default=MANIFEST, help="path of the targets manifest")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="print the target names as JSON array")
    refs = commands.add_parser("refs", help="print one '<repo>:<ref>' line per repo of a target")
    refs.add_argument("target")
    args = parser.parse_args(argv)

    try:
        if args.command == "list":
            print(json.dumps(list(load_targets(args.manifest))))
        else:
            for repo, ref in load_target(args.target, args.manifest).repos.items():
                print(f"{repo}:{ref}")
    except ManifestError as err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
