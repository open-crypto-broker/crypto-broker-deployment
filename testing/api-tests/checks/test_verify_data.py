"""Checks of the VerifyData API with the reference signatures of OpenSSL and fresh ones."""

import pytest

from checks.signatures import DATA, openssl_sign, signature_params

pytestmark = pytest.mark.api("verify-data")

# Payload that differs from the signed one
TAMPERED_DATA = DATA.replace("payload", "pay1oad")


@pytest.mark.parametrize(("key", "signature_format"), signature_params())
def test_verify_data(client, key, signature_format):
    signature = key.reference_signature(signature_format).hex()

    result = client.verify_data(key.profile, key.public_key, DATA, signature, signature_format)
    assert result.valid is True, "Reference signature of OpenSSL is not valid"

    result = client.verify_data(key.profile, key.public_key, TAMPERED_DATA, signature, signature_format)
    assert result.valid is False, "Reference signature is valid for tampered data"


@pytest.mark.parametrize(("key", "signature_format"), signature_params())
def test_verifies_openssl(client, openssl, openssl_ml_dsa, tmp_path, key, signature_format):
    # A fresh signature, which differs from the reference for the randomized ECDSA and ML-DSA
    if key.digest is None and not openssl_ml_dsa:
        pytest.skip("OpenSSL supports ML-DSA only from version 3.5 on and cannot sign the data")
    signature = openssl_sign(openssl, key, signature_format, tmp_path).hex()

    result = client.verify_data(key.profile, key.public_key, DATA, signature, signature_format)
    assert result.valid is True, "Signature of OpenSSL is not valid"

    result = client.verify_data(key.profile, key.public_key, TAMPERED_DATA, signature, signature_format)
    assert result.valid is False, "Signature of OpenSSL is valid for tampered data"
