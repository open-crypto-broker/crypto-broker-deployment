"""Unit tests of the Markdown matrices of the matrix checks (harness/report.py)."""

from harness.report import (
    ACCEPTED,
    MAX_MESSAGE_LENGTH,
    REJECTED_BY_CLIENT,
    REJECTED_BY_SERVER,
    SIGNED,
    CompatibilityResult,
    KeyFormatResult,
    compatibility_matrix,
    escape,
    key_format_matrix,
)


def key_format(key_file, client, outcome, expected=ACCEPTED, message=""):
    return KeyFormatResult(
        key_file=key_file,
        description="PKCS#8, PEM",
        api="sign-data",
        client=client,
        expected=expected,
        outcome=outcome,
        message=message,
    )


def compatibility(issuer, csr, client, outcome, expected=SIGNED, message=""):
    return CompatibilityResult(
        profile="Default",
        issuer=issuer,
        csr=csr,
        client=client,
        expected=expected,
        outcome=outcome,
        message=message,
    )


def table(matrix: str, header: str) -> list[str]:
    """Rows of the table with the header line, without the separator line."""
    lines = matrix.splitlines()
    start = lines.index(header) + 2
    end = next((i for i in range(start, len(lines)) if not lines[i].startswith("|")), len(lines))
    return lines[start:end]


def test_key_format_matrix():
    results = [
        key_format(
            "b.pem", "js", REJECTED_BY_SERVER, REJECTED_BY_CLIENT, "sign-data failed: 3 INVALID_ARGUMENT: a | b"
        ),
        key_format("a.pem", "go", ACCEPTED),
        key_format("b.pem", "go", REJECTED_BY_CLIENT, REJECTED_BY_CLIENT, "sign-data failed:\nwrong label"),
    ]

    matrix = key_format_matrix(results, clients=["go", "js"], target="main")

    assert "target 'main'" in matrix
    assert table(matrix, "| Key file | Format | API | Expected | go | js |") == [
        "| a.pem | PKCS#8, PEM | sign-data | ✅ | ✅ | - |",
        "| b.pem | PKCS#8, PEM | sign-data | ❌ client | ❌ client | ⚠️ ❌ server |",
    ]
    assert table(matrix, "| Key file | Client | Message |") == [
        "| b.pem | go | `sign-data failed: wrong label` |",
        "| b.pem | js | `sign-data failed: 3 INVALID_ARGUMENT: a \\| b` |",
    ]


def test_key_format_matrix_without_rejections():
    matrix = key_format_matrix([key_format("a.pem", "go", ACCEPTED)], clients=["go"], target="main")

    assert "Rejection Messages" not in matrix


def test_compatibility_matrix():
    results = [
        compatibility("test-CA-rsa-3072", "csr-rsa-2048", "go", SIGNED),
        compatibility("test-CA-rsa-3072", "csr-nist-secp256r1", "go", REJECTED_BY_SERVER, REJECTED_BY_SERVER, "no"),
        compatibility("test-CA-ml-dsa-65", "csr-rsa-2048", "go", REJECTED_BY_SERVER, SIGNED, "rpc error: <nil>"),
    ]

    matrix = compatibility_matrix(results, clients=["go", "js"], target="main")

    header = "| Issuer↓ \\ CSR➔ | CSR-RSA-2048 | CSR-NIST-SECP256R1 |"
    go, js = matrix.split("## Js Client")
    assert '### Profile "Default"' in go
    assert table(go, header) == [
        "| TEST-CA-RSA-3072 | ✅ | ❌ |",
        "| TEST-CA-ML-DSA-65 | ⚠️ ❌ | - |",
    ]
    assert table(js, header) == ["| TEST-CA-RSA-3072 | - | - |", "| TEST-CA-ML-DSA-65 | - | - |"]
    assert table(matrix, "| Client | Profile | Issuer | CSR | Expected | Message |") == [
        "| go | Default | test-CA-ml-dsa-65 | csr-rsa-2048 | signed | `rpc error: <nil>` |"
    ]


def test_compatibility_matrix_without_deviations():
    matrix = compatibility_matrix(
        [compatibility("test-CA-rsa-3072", "csr-rsa-2048", "go", SIGNED)], clients=["go"], target="main"
    )

    assert "Deviations" not in matrix


def test_escape():
    assert escape("") == ""
    assert escape("a `b`\n c") == "`a 'b' c`"
    shortened = escape("x" * (MAX_MESSAGE_LENGTH + 1))
    assert shortened == f"`{'x' * (MAX_MESSAGE_LENGTH - 3)}...`"
