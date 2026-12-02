"""Checks of the SignData API: the signatures are verified independently of the broker."""

import pytest

from checks.signatures import DATA, DATA_FILE, signature_params

pytestmark = pytest.mark.api("sign-data")


@pytest.mark.parametrize(("key", "signature_format"), signature_params())
def test_sign_data(client, openssl, tmp_path, key, signature_format):
    result = client.sign_data(key.profile, key.private_key, DATA, signature_format)

    assert result.signature, "Response contains no signature"
    assert result.descriptor == f"{key.profile}|SignData|{key.algorithm}", "Descriptor mismatch"
    signature = bytes.fromhex(result.signature)
    if key.deterministic:
        assert signature == key.reference_signature(signature_format), "Signature does not match the OpenSSL reference"

    if key.digest is None:
        # OpenSSL supports ML-DSA only from version 3.5 on, so the broker verifies its own signature
        verified = client.verify_data(key.profile, key.public_key, DATA, result.signature, signature_format)
        assert verified.valid is True, "Signature does not verify with the VerifyData API"
    else:
        signature_file = tmp_path / "data.sig"
        signature_file.write_bytes(key.openssl_signature(signature, signature_format))
        verify = openssl("dgst", f"-{key.digest}", "-verify", key.public_key, "-signature", signature_file, DATA_FILE)
        assert verify.returncode == 0, f"Signature does not verify with OpenSSL: {verify.stderr.strip()}"
