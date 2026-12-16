"""Signature fixtures of the sign-data and verify-data checks.

The keys and the reference signatures of OpenSSL in testing/sign-verify/artifacts
are generated with 'task -t testing/sign-verify/Taskfile.yaml sign-data-test'.
The composite (hybrid) key and signature are not used, as the native engine of
the server does not support the hybrid signing mode.
"""

import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import pytest

from harness import REPO_ROOT

ARTIFACT_DIR = REPO_ROOT / "testing" / "sign-verify" / "artifacts"

# Signed payload, including its trailing newline
DATA_FILE = ARTIFACT_DIR / "test.txt"
DATA = DATA_FILE.read_text()

# Runner of the 'openssl' fixture (checks/conftest.py)
OpenSSL = Callable[..., subprocess.CompletedProcess[str]]


@dataclass(frozen=True)
class SigningKey:
    profile: str  # signing profile (testing/profiles)
    algorithm: str  # algorithm of the SignData descriptor
    private_key: Path
    public_key: Path
    reference: Path  # signature of DATA created by OpenSSL, DER encoded for ECDSA
    digest: str | None  # OpenSSL digest of a legacy signature; None for ML-DSA, which signs the data itself
    ecdsa_size: int | None = None  # size of r and s in a RAW ECDSA signature
    deterministic: bool = False  # signing DATA always gives the reference signature

    def reference_signature(self, signature_format: str) -> bytes:
        signature = self.reference.read_bytes()
        if self.ecdsa_size is not None and signature_format == "raw":
            return ecdsa_der_to_raw(signature, self.ecdsa_size)
        return signature

    def openssl_signature(self, signature: bytes, signature_format: str) -> bytes:
        """Convert a signature of the broker to the encoding of OpenSSL (DER for ECDSA)."""
        if self.ecdsa_size is not None and signature_format == "raw":
            return ecdsa_raw_to_der(signature)
        return signature


ECDSA_P384 = SigningKey(
    profile="SIGN_ECDSA_P384_SHA384",
    algorithm="ecdsa-with-sha-384",
    private_key=ARTIFACT_DIR / "ec-secp384r1-priv.pem",
    public_key=ARTIFACT_DIR / "ec-secp384r1-pub.pem",
    reference=ARTIFACT_DIR / "test.txt.ecdsa.sig",
    digest="sha384",
    ecdsa_size=48,
)
# PKCS#1 v1.5 padding, so the signature is deterministic
RSA_3072 = SigningKey(
    profile="SIGN_RSA3072_SHA256",
    algorithm="rsa-with-sha-256",
    private_key=ARTIFACT_DIR / "rsa-3072-priv.pem",
    public_key=ARTIFACT_DIR / "rsa-3072-pub.pem",
    reference=ARTIFACT_DIR / "test.txt.rsa.sig",
    digest="sha256",
    deterministic=True,
)
ML_DSA_65 = SigningKey(
    profile="SIGN_MLDSA65",
    algorithm="ml-dsa-65",
    private_key=ARTIFACT_DIR / "mldsa65-priv.pem",
    public_key=ARTIFACT_DIR / "mldsa65-pub.pem",
    reference=ARTIFACT_DIR / "test.txt.mldsa.sig",
    digest=None,
)

# Signature formats per key; RAW and DER only differ for ECDSA
CASES = [
    (ECDSA_P384, "der"),
    (ECDSA_P384, "raw"),
    (RSA_3072, "der"),
    (ML_DSA_65, "raw"),
]


def openssl_sign(openssl: OpenSSL, key: SigningKey, signature_format: str, tmp_path: Path) -> bytes:
    """Sign DATA with OpenSSL; returns the signature in the signature format."""
    signature_file = tmp_path / "openssl.sig"
    sign = openssl("pkeyutl", "-sign", *pkeyutl_options(key), "-inkey", key.private_key, "-out", signature_file)
    if sign.returncode != 0:
        raise RuntimeError(f"OpenSSL cannot sign: {sign.stderr.strip()}")
    signature = signature_file.read_bytes()
    if key.ecdsa_size is not None and signature_format == "raw":
        return ecdsa_der_to_raw(signature, key.ecdsa_size)
    return signature


def openssl_verify(
    openssl: OpenSSL, key: SigningKey, signature: bytes, signature_format: str, tmp_path: Path
) -> subprocess.CompletedProcess[str]:
    """Verify a signature of DATA in the signature format with OpenSSL."""
    signature_file = tmp_path / "broker.sig"
    signature_file.write_bytes(key.openssl_signature(signature, signature_format))
    public_key = ("-pubin", "-inkey", key.public_key)
    return openssl("pkeyutl", "-verify", *pkeyutl_options(key), *public_key, "-sigfile", signature_file)


def pkeyutl_options(key: SigningKey) -> list[str]:
    # One-shot signing of the data, as ML-DSA requires; RSA and ECDSA hash it with the digest first
    digest = ["-digest", key.digest] if key.digest else []
    return ["-rawin", *digest, "-in", str(DATA_FILE)]


def signature_params() -> list:
    """Parameters (key, signature_format) of the checks, with IDs such as "SIGN_MLDSA65/RAW"."""
    return [pytest.param(key, fmt, id=f"{key.profile}/{fmt.upper()}") for key, fmt in CASES]


def ecdsa_der_to_raw(der: bytes, size: int) -> bytes:
    """Convert a DER encoded ECDSA signature (SEQUENCE of the INTEGERs r and s) to r || s."""
    content, rest = der_value(der, 0x30)
    if rest:
        raise ValueError("trailing bytes after the ECDSA signature")
    r, content = der_value(content, 0x02)
    s, content = der_value(content, 0x02)
    if content:
        raise ValueError("ECDSA signature has more than two INTEGERs")
    return int.from_bytes(r).to_bytes(size) + int.from_bytes(s).to_bytes(size)


def ecdsa_raw_to_der(raw: bytes) -> bytes:
    """Convert a RAW ECDSA signature r || s to DER."""
    size = len(raw) // 2
    integers = b"".join(der_integer(int.from_bytes(part)) for part in (raw[:size], raw[size:]))
    return der_tlv(0x30, integers)


def der_value(data: bytes, tag: int) -> tuple[bytes, bytes]:
    """Return the value of the DER element with the tag at the start of data, and the bytes after it."""
    if len(data) < 2 or data[0] != tag:
        raise ValueError(f"expected DER tag {tag:#04x}")
    length, offset = data[1], 2
    if length & 0x80:
        count = length & 0x7F
        length, offset = int.from_bytes(data[2 : 2 + count]), 2 + count
    if len(data) < offset + length:
        raise ValueError("truncated DER element")
    return data[offset : offset + length], data[offset + length :]


def der_integer(value: int) -> bytes:
    # One more byte than needed for the bits keeps the sign bit clear
    return der_tlv(0x02, value.to_bytes(value.bit_length() // 8 + 1))


def der_tlv(tag: int, value: bytes) -> bytes:
    length = len(value)
    if length < 0x80:
        return bytes([tag, length]) + value
    encoded = length.to_bytes((length.bit_length() + 7) // 8)
    return bytes([tag, 0x80 | len(encoded)]) + encoded + value
