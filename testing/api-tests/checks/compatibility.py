"""Fixtures of the compatibility checks: SignCertificate with every profile, CA and CSR.

A profile signs a CSR with a CA if the key of the CSR satisfies its Subject key
constraints and the key of the CA its Issuer key constraints; otherwise the server
rejects the request. The key algorithm and size follow from the file names, e.g.
"csr-rsa-2048" or "test-CA-nist-secp384r1".
"""

import re
from dataclasses import dataclass
from functools import cache

import pytest
import yaml

from harness import REPO_ROOT
from harness.report import REJECTED_BY_SERVER, SIGNED
from harness.server import PROFILES_DIR

CA_DIR = REPO_ROOT / "testing" / "certificates" / "test-ca"
CSR_DIR = REPO_ROOT / "testing" / "certificates" / "test-csr"
PROFILES_FILE = REPO_ROOT / PROFILES_DIR / "Profiles.yaml"

# Profiles with SignCertificate in the order of the matrix
PROFILES = (
    "PQ-Default",
    "Default",
    "KSA-MODERATE-2020",
    "KSA-ADVANCED-2020",
    "FIPS-140-3-128bit",
    "FIPS-140-3-192bit",
    "FIPS-140-3-256bit",
)

KEY_NAME = re.compile(r"-(?:rsa-(?P<rsa>\d+)|nist-secp(?P<ecdsa>\d+)r1|(?P<other>[a-z0-9-]+?))$")
# Order of the algorithms in the matrix; keys of other algorithms come last
ALGORITHMS = ("RSA", "ECDSA", "ML-DSA-44", "ML-DSA-65", "ML-DSA-87")


@dataclass(frozen=True, order=True)
class Key:
    algorithm: str  # name of the key constraints in the profiles, e.g. "ECDSA"; else the name in the file name
    size: int  # bits; 0 if the size is not part of the name


def key_of(name: str) -> Key:
    match = KEY_NAME.search(name)
    if match is None:
        raise ValueError(f"{name}: unknown key algorithm")
    if match["rsa"]:
        return Key("RSA", int(match["rsa"]))
    if match["ecdsa"]:
        return Key("ECDSA", int(match["ecdsa"]))
    return Key(match["other"].upper(), 0)


def sort_key(name: str) -> tuple[int, int]:
    key = key_of(name)
    order = ALGORITHMS.index(key.algorithm) if key.algorithm in ALGORITHMS else len(ALGORITHMS)
    return order, key.size


def issuers() -> list[str]:
    """CA names (test-CA-<key>), each with its key test-CA-<key>.pem and certificate cert-test-CA-<key>.pem."""
    return sorted((path.stem for path in CA_DIR.glob("test-CA-*.pem")), key=sort_key)


def csrs() -> list[str]:
    return sorted((path.stem for path in CSR_DIR.glob("csr-*.csr")), key=sort_key)


@cache
def key_constraints(profile: str) -> dict[str, dict[str, dict[str, int]]]:
    """Subject and Issuer key constraints of SignCertificate, e.g. {"Subject": {"RSA": {"MinKeySize": 2048, ...}}}."""
    profiles = yaml.safe_load(PROFILES_FILE.read_text())["Profiles"]
    for entry in profiles:
        if entry["Name"] == profile:
            return entry["API"]["SignCertificate"]["KeyConstraints"]
    raise ValueError(f"{PROFILES_FILE}: no profile {profile}")


def satisfies(key: Key, constraints: dict[str, dict[str, int]]) -> bool:
    """Like the server, a missing or zero MinKeySize/MaxKeySize does not limit the size, e.g. "ML-DSA-87: {}"."""
    if key.algorithm not in constraints:
        return False
    limits = constraints[key.algorithm] or {}
    min_size, max_size = limits.get("MinKeySize", 0), limits.get("MaxKeySize", 0)
    return (not min_size or key.size >= min_size) and (not max_size or key.size <= max_size)


def expected_outcome(profile: str, issuer: str, csr: str) -> str:
    constraints = key_constraints(profile)
    signed = satisfies(key_of(csr), constraints["Subject"]) and satisfies(key_of(issuer), constraints["Issuer"])
    return SIGNED if signed else REJECTED_BY_SERVER


def compatibility_params() -> list:
    """Parameters (profile, issuer, csr, expected) of the checks, with IDs "<profile>/<issuer>/<csr>"."""
    return [
        pytest.param(profile, issuer, csr, expected_outcome(profile, issuer, csr), id=f"{profile}/{issuer}/{csr}")
        for profile in PROFILES
        for issuer in issuers()
        for csr in csrs()
    ]
