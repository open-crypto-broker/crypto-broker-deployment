"""Checks of the DecryptData API: AES-GCM known-answer tests."""

import pytest

from checks.aes_gcm import PLAINTEXT, kat_params

pytestmark = pytest.mark.api("decrypt-data")


@pytest.mark.parametrize(("profile", "kat"), kat_params())
def test_decrypt_data(client, profile, kat):
    result = client.decrypt_data(profile, kat.key, kat.nonce, kat.aad, kat.tag, kat.ciphertext)

    assert result.plaintext == PLAINTEXT, "Decrypted plaintext does not match original"
