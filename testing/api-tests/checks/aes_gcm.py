"""AES-GCM known-answer test fixtures of the encrypt-data and decrypt-data checks.

Each fixture in testing/encryption holds the hex-encoded KEY, NONCE, AAD and the
expected CIPHERTEXT and TAG for the plaintext below (caller-managed rawKey flow).
"""

from dataclasses import dataclass
from pathlib import Path

import pytest

from harness import REPO_ROOT

# Plaintext of the known-answer tests (without quotes): "Welcome CryptoBroker"
PLAINTEXT = "Welcome CryptoBroker"

FIXTURE_DIR = REPO_ROOT / "testing" / "encryption"

# Encryption profile (testing/profiles) and its fixture file
FIXTURES = {
    "FIPS-140-3-128bit": "aes-128-gcm.env",
    "FIPS-140-3-192bit": "aes-192-gcm.env",
    "FIPS-140-3-256bit": "aes-256-gcm.env",
}


@dataclass(frozen=True)
class AesGcmKat:
    key: str
    nonce: str
    aad: str
    ciphertext: str
    tag: str


def load_kat(path: Path) -> AesGcmKat:
    values = {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            name, _, value = line.partition("=")
            values[name] = value
    return AesGcmKat(
        key=values["KEY"],
        nonce=values["NONCE"],
        aad=values["AAD"],
        ciphertext=values["CIPHERTEXT"],
        tag=values["TAG"],
    )


def kat_params() -> list:
    """Parameters (profile, kat) of the checks, one per encryption profile."""
    return [pytest.param(profile, load_kat(FIXTURE_DIR / file), id=profile) for profile, file in FIXTURES.items()]
