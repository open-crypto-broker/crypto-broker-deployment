"""AES-GCM known-answer test fixtures of the encrypt-data and decrypt-data checks.

Each fixture in testing/encryption holds the hex-encoded KEY, NONCE, AAD and the
expected CIPHERTEXT and TAG for the plaintext below (caller-managed rawKey flow).
The file name is the algorithm of the descriptor, which states the size of the key.

The round trips encrypt with the broker and decrypt with OpenSSL, and the other way
around. The OpenSSL CLI does not support AEAD ciphers ('openssl enc'), so OpenSSL is
called through the 'cryptography' package, which bundles it.
"""

import os
from dataclasses import dataclass
from pathlib import Path

import pytest
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from harness import REPO_ROOT

# Plaintext of the known-answer tests (without quotes): "Welcome CryptoBroker"
PLAINTEXT = "Welcome CryptoBroker"

# Plaintext of the round trips: differs from the KATs and ends with a partial block (44 bytes)
ROUND_TRIP_PLAINTEXT = "OpenSSL round trip through the Crypto Broker"

# Size of the authentication tag in bytes
TAG_SIZE = 16

FIXTURE_DIR = REPO_ROOT / "testing" / "encryption"

# Encryption profile (testing/profiles) and its fixture file
FIXTURES = {
    "FIPS-140-3-128bit": "aes-128-gcm.env",
    "FIPS-140-3-192bit": "aes-192-gcm.env",
    "FIPS-140-3-256bit": "aes-256-gcm.env",
}


@dataclass(frozen=True)
class AesGcmKat:
    algorithm: str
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
        algorithm=path.stem,
        key=values["KEY"],
        nonce=values["NONCE"],
        aad=values["AAD"],
        ciphertext=values["CIPHERTEXT"],
        tag=values["TAG"],
    )


def kat_params() -> list:
    """Parameters (profile, kat) of the checks, one per encryption profile."""
    return [pytest.param(profile, load_kat(FIXTURE_DIR / file), id=profile) for profile, file in FIXTURES.items()]


@dataclass(frozen=True)
class AesGcmInput:
    """Hex-encoded key, nonce and AAD of a round trip."""

    key: str
    nonce: str
    aad: str


def random_input(kat: AesGcmKat) -> AesGcmInput:
    """Random key, nonce and AAD with the sizes of the KAT, so that the key size matches the profile."""
    return AesGcmInput(*(os.urandom(len(bytes.fromhex(value))).hex() for value in (kat.key, kat.nonce, kat.aad)))


def openssl_encrypt(inp: AesGcmInput, plaintext: str) -> tuple[str, str]:
    """Encrypt with OpenSSL; returns the hex-encoded ciphertext and tag."""
    sealed = AESGCM(bytes.fromhex(inp.key)).encrypt(
        bytes.fromhex(inp.nonce), plaintext.encode(), bytes.fromhex(inp.aad)
    )
    return sealed[:-TAG_SIZE].hex(), sealed[-TAG_SIZE:].hex()


def openssl_decrypt(inp: AesGcmInput, ciphertext: str, tag: str) -> str:
    """Decrypt with OpenSSL; raises cryptography.exceptions.InvalidTag if the authentication fails."""
    plaintext = AESGCM(bytes.fromhex(inp.key)).decrypt(
        bytes.fromhex(inp.nonce), bytes.fromhex(ciphertext + tag), bytes.fromhex(inp.aad)
    )
    return plaintext.decode()
