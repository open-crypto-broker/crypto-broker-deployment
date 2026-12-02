"""Checks of the EncryptData API: AES-GCM known-answer tests."""

import pytest

from checks.aes_gcm import PLAINTEXT, kat_params

pytestmark = pytest.mark.api("encrypt-data")


@pytest.mark.parametrize(("profile", "kat"), kat_params())
def test_encrypt_data(client, profile, kat):
    result = client.encrypt_data(profile, kat.key, kat.nonce, kat.aad, PLAINTEXT)

    assert result.ciphertext == kat.ciphertext, "Ciphertext does not match expected KAT"
    assert result.tag == kat.tag, "Authentication tag does not match expected KAT"
    assert result.descriptor == f"{profile}|EncryptData|aes-gcm", "Descriptor mismatch"
