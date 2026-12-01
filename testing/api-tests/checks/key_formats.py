"""Key format fixtures of the key format checks (testing/key-formats).

Keys are sent to the server as DER only: the clients accept DER or a single PEM block
with the label PRIVATE KEY or PUBLIC KEY and decode it, the server parses the DER.
Other PEM input must be rejected by the client; DER input, and PEM blocks with the
right label but the wrong content, can only be rejected by the server.

Private keys must be unencrypted PKCS#8 without trailing data, public keys must be a
SubjectPublicKeyInfo (SPKI). ML-DSA private keys must hold the seed only, as Go's
crypto/x509 parses no other form.

Every file name is "<algorithm>-<variant>", e.g. "ec-P-384-pkcs8.pem".
"""

from dataclasses import dataclass
from pathlib import Path

import pytest

from harness import REPO_ROOT
from harness.report import ACCEPTED, REJECTED_BY_CLIENT, REJECTED_BY_SERVER

KEY_FORMAT_DIR = REPO_ROOT / "testing" / "key-formats"

# File name prefix of the key algorithm and the signing profile (testing/profiles) of its checks
PROFILES = {
    "ec-P-384": "SIGN_ECDSA_P384_SHA384",
    "rsa-3072": "SIGN_RSA3072_SHA256",
    "ml-dsa-65": "SIGN_MLDSA65",
}

# Structurally valid signature (hex, RAW format) that verifies with none of the keys: verify-data accepts
# a public key if it answers with valid or invalid, so that a rejection is caused by the key only
PLACEHOLDER_SIGNATURES = {
    "ec-P-384": ("00" * 47 + "01") * 2,  # r = s = 1
    "rsa-3072": "00" * 384,
    "ml-dsa-65": "00" * 3309,
}


@dataclass(frozen=True)
class Variant:
    description: str
    private: bool  # private keys are checked with sign-data, public keys and certificates with verify-data
    expected: str  # ACCEPTED, REJECTED_BY_CLIENT or REJECTED_BY_SERVER


VARIANTS = {
    "pkcs8.pem": Variant("PKCS#8, PEM", private=True, expected=ACCEPTED),
    "pkcs8.der": Variant("PKCS#8, DER", private=True, expected=ACCEPTED),
    "pkcs8-v2.pem": Variant("PKCS#8 v2 (OneAsymmetricKey) with public key, PEM", private=True, expected=ACCEPTED),
    "pkcs8-v2.der": Variant("PKCS#8 v2 (OneAsymmetricKey) with public key, DER", private=True, expected=ACCEPTED),
    "pkcs8-encrypted.pem": Variant("Encrypted PKCS#8, PEM", private=True, expected=REJECTED_BY_CLIENT),
    "pkcs8-two-blocks.pem": Variant("PKCS#8, PEM with two blocks", private=True, expected=REJECTED_BY_CLIENT),
    "pkcs8-wrong-label.pem": Variant(
        "PKCS#8, PEM with label UNKNOWN PRIVATE KEY", private=True, expected=REJECTED_BY_CLIENT
    ),
    "pkcs8-trailing-bytes.der": Variant("PKCS#8, DER with trailing bytes", private=True, expected=REJECTED_BY_SERVER),
    "sec1.pem": Variant("SEC1, PEM", private=True, expected=REJECTED_BY_CLIENT),
    "sec1.der": Variant("SEC1, DER", private=True, expected=REJECTED_BY_SERVER),
    "sec1-encrypted.pem": Variant("Encrypted SEC1, PEM", private=True, expected=REJECTED_BY_CLIENT),
    "sec1-with-params.pem": Variant("SEC1, PEM with EC PARAMETERS block", private=True, expected=REJECTED_BY_CLIENT),
    "sec1-as-pkcs8.pem": Variant("SEC1 in a PRIVATE KEY PEM block", private=True, expected=REJECTED_BY_SERVER),
    "pkcs1.pem": Variant("PKCS#1, PEM", private=True, expected=REJECTED_BY_CLIENT),
    "pkcs1.der": Variant("PKCS#1, DER", private=True, expected=REJECTED_BY_SERVER),
    "pkcs1-encrypted.pem": Variant("Encrypted PKCS#1, PEM", private=True, expected=REJECTED_BY_CLIENT),
    "pkcs1-as-pkcs8.pem": Variant("PKCS#1 in a PRIVATE KEY PEM block", private=True, expected=REJECTED_BY_SERVER),
    "combined.pem": Variant("PKCS#8 with seed and expanded key, PEM", private=True, expected=REJECTED_BY_SERVER),
    "combined.der": Variant("PKCS#8 with seed and expanded key, DER", private=True, expected=REJECTED_BY_SERVER),
    "expanded.pem": Variant("PKCS#8 with expanded key only, PEM", private=True, expected=REJECTED_BY_SERVER),
    "expanded.der": Variant("PKCS#8 with expanded key only, DER", private=True, expected=REJECTED_BY_SERVER),
    "spki.pem": Variant("SPKI, PEM", private=False, expected=ACCEPTED),
    "spki.der": Variant("SPKI, DER", private=False, expected=ACCEPTED),
    "spki-two-blocks.pem": Variant("SPKI, PEM with two blocks", private=False, expected=REJECTED_BY_CLIENT),
    "spki-wrong-label.pem": Variant(
        "SPKI, PEM with label UNKNOWN PUBLIC KEY", private=False, expected=REJECTED_BY_CLIENT
    ),
    "spki-trailing-bytes.der": Variant("SPKI, DER with trailing bytes", private=False, expected=REJECTED_BY_SERVER),
    "pkcs1-public.pem": Variant("PKCS#1 public key, PEM", private=False, expected=REJECTED_BY_CLIENT),
    "pkcs1-public.der": Variant("PKCS#1 public key, DER", private=False, expected=REJECTED_BY_SERVER),
    "certificate.pem": Variant("X.509 certificate, PEM", private=False, expected=REJECTED_BY_CLIENT),
    "certificate.der": Variant("X.509 certificate, DER", private=False, expected=REJECTED_BY_SERVER),
}


@dataclass(frozen=True)
class KeyFile:
    path: Path
    algorithm: str  # key of PROFILES
    variant: Variant

    @property
    def profile(self) -> str:
        return PROFILES[self.algorithm]

    @property
    def placeholder_signature(self) -> str:
        return PLACEHOLDER_SIGNATURES[self.algorithm]


def key_file(path: Path) -> KeyFile:
    """Return the algorithm and variant of a key file; raises ValueError for an unknown file name."""
    for algorithm in PROFILES:
        variant = path.name.removeprefix(f"{algorithm}-")
        if variant != path.name and variant in VARIANTS:
            return KeyFile(path=path, algorithm=algorithm, variant=VARIANTS[variant])
    raise ValueError(f"{path.name}: unknown key algorithm or variant, add it to {__name__}")


def key_files(private: bool) -> list[KeyFile]:
    return [key for key in map(key_file, sorted(KEY_FORMAT_DIR.iterdir())) if key.variant.private == private]


def key_file_params(private: bool) -> list:
    """Parameters (key) of the checks of private or public key files, with the file name as ID."""
    return [pytest.param(key, id=key.path.name) for key in key_files(private)]
