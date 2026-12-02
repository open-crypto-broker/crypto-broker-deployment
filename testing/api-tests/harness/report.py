"""Markdown matrices of the API checks, written next to the JUnit XML.

A matrix check records one result per test case with the 'record_matrix_result' fixture
(checks/conftest.py); at the end of the session, every matrix with results is rendered:

- key-formats.md: which key files of testing/key-formats the clients accept or reject
- compatibility-matrix.md: which profile signs which CSR with which CA (SignCertificate)
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

ACCEPTED = "accepted"
SIGNED = "signed"
REJECTED_BY_CLIENT = "rejected by client"
REJECTED_BY_SERVER = "rejected by server"

KEY_FORMAT_CELLS = {ACCEPTED: "✅", REJECTED_BY_CLIENT: "❌ client", REJECTED_BY_SERVER: "❌ server"}
# A CSR is either signed or rejected by the profile; a client error is never expected
COMPATIBILITY_CELLS = {SIGNED: "✅", REJECTED_BY_SERVER: "❌", REJECTED_BY_CLIENT: "❌ client"}

LEGEND_NO_RESULT = "- no result (client not tested, or the check failed before its outcome, see the JUnit XML)"
# Error messages are shortened, as Markdownlint limits the line length to 500 characters
MAX_MESSAGE_LENGTH = 300


@dataclass(frozen=True)
class KeyFormatResult:
    key_file: str
    description: str
    api: str
    client: str
    expected: str  # ACCEPTED, REJECTED_BY_CLIENT or REJECTED_BY_SERVER
    outcome: str  # ACCEPTED, REJECTED_BY_CLIENT or REJECTED_BY_SERVER
    message: str  # error message of a rejection

    @property
    def as_expected(self) -> bool:
        return self.outcome == self.expected


@dataclass(frozen=True)
class CompatibilityResult:
    profile: str
    issuer: str
    csr: str
    client: str
    expected: str  # SIGNED or REJECTED_BY_SERVER
    outcome: str  # SIGNED, REJECTED_BY_SERVER or REJECTED_BY_CLIENT
    message: str  # error message of a rejection

    @property
    def as_expected(self) -> bool:
        return self.outcome == self.expected


@dataclass(frozen=True)
class Matrix:
    file_name: str
    property_prefix: str  # prefix of the result fields in the JUnit test case properties
    render: Callable[[list, list[str], str], str]  # (results, clients, target) -> Markdown


def key_format_matrix(results: list[KeyFormatResult], clients: list[str], target: str) -> str:
    """Render one row per key file and one column per client, followed by the rejection messages."""
    rows: dict[str, dict[str, KeyFormatResult]] = {}
    for result in sorted(results, key=lambda result: result.key_file):
        rows.setdefault(result.key_file, {})[result.client] = result

    lines = [
        "# Key Format Matrix",
        "",
        f"Key files of testing/key-formats sent by the clients to the server of target '{target}'. "
        "Private keys are checked with sign-data, public keys and certificates with verify-data.",
        "",
        "Keys are sent as DER only: the client library must reject PEM input that is not a single PRIVATE KEY or "
        "PUBLIC KEY block, the server must reject invalid DER.",
        "",
        "Legend: ✅ accepted, ❌ rejected by the client library or the server, "
        f"⚠️ differs from the expected outcome, {LEGEND_NO_RESULT}",
        "",
        f"| Key file | Format | API | Expected | {' | '.join(clients)} |",
        f"| --- | --- | --- | :---: | {' | '.join(':---:' for _ in clients)} |",
    ]
    for key_file, by_client in rows.items():
        first = next(iter(by_client.values()))
        cells = [cell(by_client.get(client), KEY_FORMAT_CELLS) for client in clients]
        expected = KEY_FORMAT_CELLS[first.expected]
        lines.append(f"| {key_file} | {first.description} | {first.api} | {expected} | {' | '.join(cells)} |")

    rejections = [result for result in sorted(results, key=lambda r: (r.key_file, r.client)) if result.message]
    if rejections:
        lines += ["", "## Rejection Messages", "", "| Key file | Client | Message |", "| --- | --- | --- |"]
        lines += [f"| {r.key_file} | {r.client} | {escape(r.message)} |" for r in rejections]
    return "\n".join(lines) + "\n"


def compatibility_matrix(results: list[CompatibilityResult], clients: list[str], target: str) -> str:
    """Render one table per client and profile, with a row per CA and a column per CSR, in the order of the checks."""
    profiles = unique(result.profile for result in results)
    issuers = unique(result.issuer for result in results)
    csrs = unique(result.csr for result in results)
    by_case = {(r.client, r.profile, r.issuer, r.csr): r for r in results}

    lines = [
        "# Clients Compatibility Matrix",
        "",
        f"Which profile signs which CSR with which CA certificate (SignCertificate), for the target '{target}'. "
        "The expected outcome follows from the Subject and Issuer key constraints of the profile "
        "(testing/profiles/Profiles.yaml).",
        "",
        f"Legend: ✅ signed, ❌ rejected by the profile, ⚠️ differs from the expected outcome, {LEGEND_NO_RESULT}",
    ]
    for client in clients:
        lines += ["", f"## {client.title()} Client"]
        for profile in profiles:
            header = " | ".join(csr.upper() for csr in csrs)
            lines += [
                "",
                f'### Profile "{profile}"',
                "",
                f"| Issuer↓ \\ CSR➔ | {header} |",
                f"| --- | {' | '.join(':---:' for _ in csrs)} |",
            ]
            for issuer in issuers:
                cells = [cell(by_case.get((client, profile, issuer, csr)), COMPATIBILITY_CELLS) for csr in csrs]
                lines.append(f"| {issuer.upper()} | {' | '.join(cells)} |")

    deviations = [result for result in results if not result.as_expected]
    if deviations:
        lines += ["", "## Deviations", "", "| Client | Profile | Issuer | CSR | Expected | Message |"]
        lines.append("| --- | --- | --- | --- | --- | --- |")
        lines += [
            f"| {r.client} | {r.profile} | {r.issuer} | {r.csr} | {r.expected} | {escape(r.message) or r.outcome} |"
            for r in deviations
        ]
    return "\n".join(lines) + "\n"


MATRICES: dict[type, Matrix] = {
    KeyFormatResult: Matrix("key-formats.md", "key_format", key_format_matrix),
    CompatibilityResult: Matrix("compatibility-matrix.md", "compatibility", compatibility_matrix),
}


def cell(result: KeyFormatResult | CompatibilityResult | None, cells: dict[str, str]) -> str:
    if result is None:
        return "-"
    return cells[result.outcome] if result.as_expected else f"⚠️ {cells[result.outcome]}"


def unique(values) -> list[str]:
    return list(dict.fromkeys(values))


def escape(text: str) -> str:
    """Show a message as code in a single table cell, shortened to keep the line length of Markdownlint."""
    text = " ".join(text.split()).replace("`", "'")
    if len(text) > MAX_MESSAGE_LENGTH:
        text = text[: MAX_MESSAGE_LENGTH - 3] + "..."
    return f"`{text}`".replace("|", "\\|") if text else ""
