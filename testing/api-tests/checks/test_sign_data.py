"""Checks of the SignData API: the signatures are verified independently of the broker, with OpenSSL."""

import pytest

from checks.signatures import DATA, openssl_verify, signature_params

pytestmark = pytest.mark.api("sign-data")


@pytest.mark.parametrize(("key", "signature_format"), signature_params())
def test_sign_data(client, key, signature_format):
    result = client.sign_data(key.profile, key.private_key, DATA, signature_format)

    assert result.signature, "Response contains no signature"
    assert result.descriptor == f"{key.profile}|SignData|{key.algorithm}", "Descriptor mismatch"
    if key.deterministic:
        signature = bytes.fromhex(result.signature)
        assert signature == key.reference_signature(signature_format), "Signature does not match the OpenSSL reference"


@pytest.mark.parametrize(("key", "signature_format"), signature_params())
def test_openssl_verifies(client, openssl, openssl_ml_dsa, tmp_path, key, signature_format):
    if key.digest is None and not openssl_ml_dsa:
        pytest.skip("OpenSSL supports ML-DSA only from version 3.5 on and cannot verify the signature")
    result = client.sign_data(key.profile, key.private_key, DATA, signature_format)
    assert result.signature, "Response contains no signature"

    verify = openssl_verify(openssl, key, bytes.fromhex(result.signature), signature_format, tmp_path)
    assert verify.returncode == 0, f"Signature does not verify with OpenSSL: {verify.stderr.strip()}"
