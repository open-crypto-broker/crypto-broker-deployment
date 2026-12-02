"""Checks of the VerifyData API with the reference signatures of OpenSSL."""

import pytest

from checks.signatures import DATA, signature_params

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
