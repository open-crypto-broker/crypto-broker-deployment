"""Unit tests of the compatibility fixtures (checks/compatibility.py)."""

import pytest

from checks.compatibility import (
    PROFILES,
    Key,
    compatibility_params,
    csrs,
    expected_outcome,
    issuers,
    key_constraints,
    key_of,
    satisfies,
)
from harness.report import REJECTED_BY_SERVER, SIGNED


@pytest.mark.parametrize(
    ("name", "key"),
    [
        ("csr-rsa-15380", Key("RSA", 15380)),
        ("csr-nist-secp224r1", Key("ECDSA", 224)),
        ("test-CA-nist-secp521r1", Key("ECDSA", 521)),
        ("test-CA-ml-dsa-65", Key("ML-DSA-65", 0)),
        ("csr-ml-dsa-87", Key("ML-DSA-87", 0)),
    ],
)
def test_key_of(name, key):
    assert key_of(name) == key


def test_fixtures_in_matrix_order():
    assert issuers()[:4] == [
        "test-CA-rsa-3072",
        "test-CA-nist-secp256r1",
        "test-CA-nist-secp384r1",
        "test-CA-nist-secp521r1",
    ]
    assert csrs() == [
        "csr-rsa-2048",
        "csr-rsa-3072",
        "csr-rsa-4096",
        "csr-rsa-8192",
        "csr-rsa-15380",
        "csr-nist-secp224r1",
        "csr-nist-secp256r1",
        "csr-nist-secp384r1",
        "csr-nist-secp521r1",
        "csr-ml-dsa-44",
        "csr-ml-dsa-65",
        "csr-ml-dsa-87",
    ]


def test_every_profile_has_sign_certificate_constraints():
    for profile in PROFILES:
        assert set(key_constraints(profile)) >= {"Subject", "Issuer"}


@pytest.mark.parametrize(
    ("profile", "issuer", "csr", "expected"),
    [
        # Default: Subject RSA 2048-4096 and ECDSA 256-521, Issuer ECDSA 384-521
        ("Default", "test-CA-nist-secp384r1", "csr-rsa-2048", SIGNED),
        ("Default", "test-CA-nist-secp384r1", "csr-rsa-8192", REJECTED_BY_SERVER),
        ("Default", "test-CA-nist-secp384r1", "csr-nist-secp224r1", REJECTED_BY_SERVER),
        ("Default", "test-CA-nist-secp256r1", "csr-rsa-2048", REJECTED_BY_SERVER),
        ("Default", "test-CA-rsa-3072", "csr-rsa-2048", REJECTED_BY_SERVER),
        # KSA-MODERATE-2020: Issuer RSA 3072-8192
        ("KSA-MODERATE-2020", "test-CA-rsa-3072", "csr-nist-secp384r1", SIGNED),
        # Only PQ-Default has key constraints for ML-DSA
        ("FIPS-140-3-256bit", "test-CA-ml-dsa-65", "csr-nist-secp521r1", REJECTED_BY_SERVER),
        ("Default", "test-CA-nist-secp384r1", "csr-ml-dsa-65", REJECTED_BY_SERVER),
        # PQ-Default: Subject ML-DSA (no size limits), RSA 4096-8192 and ECDSA 384-521, Issuer ML-DSA-87
        ("PQ-Default", "test-CA-ml-dsa-87", "csr-ml-dsa-44", SIGNED),
        ("PQ-Default", "test-CA-ml-dsa-87", "csr-ml-dsa-87", SIGNED),
        ("PQ-Default", "test-CA-ml-dsa-87", "csr-rsa-4096", SIGNED),
        ("PQ-Default", "test-CA-ml-dsa-87", "csr-rsa-8192", SIGNED),
        ("PQ-Default", "test-CA-ml-dsa-87", "csr-rsa-3072", REJECTED_BY_SERVER),
        ("PQ-Default", "test-CA-ml-dsa-87", "csr-rsa-15380", REJECTED_BY_SERVER),
        ("PQ-Default", "test-CA-ml-dsa-87", "csr-nist-secp384r1", SIGNED),
        ("PQ-Default", "test-CA-ml-dsa-87", "csr-nist-secp521r1", SIGNED),
        ("PQ-Default", "test-CA-ml-dsa-87", "csr-nist-secp256r1", REJECTED_BY_SERVER),
        ("PQ-Default", "test-CA-ml-dsa-65", "csr-ml-dsa-65", REJECTED_BY_SERVER),
        ("PQ-Default", "test-CA-nist-secp521r1", "csr-ml-dsa-65", REJECTED_BY_SERVER),
    ],
)
def test_expected_outcome(profile, issuer, csr, expected):
    assert expected_outcome(profile, issuer, csr) == expected


@pytest.mark.parametrize(
    ("key", "constraints", "expected"),
    [
        # Like the server, missing or zero limits do not limit the size
        (Key("ML-DSA-87", 0), {"ML-DSA-87": {}}, True),
        (Key("ML-DSA-87", 0), {"ML-DSA-87": None}, True),
        (Key("RSA", 15380), {"RSA": {"MinKeySize": 4096}}, True),
        (Key("RSA", 2048), {"RSA": {"MaxKeySize": 0}}, True),
        (Key("RSA", 2048), {"RSA": {"MinKeySize": 4096}}, False),
        (Key("ML-DSA-65", 0), {"ML-DSA-87": {}}, False),
    ],
)
def test_satisfies(key, constraints, expected):
    assert satisfies(key, constraints) is expected


def test_params_cover_every_combination():
    params = compatibility_params()

    assert len(params) == len(PROFILES) * len(issuers()) * len(csrs())
    assert params[0].id == "PQ-Default/test-CA-rsa-3072/csr-rsa-2048"
