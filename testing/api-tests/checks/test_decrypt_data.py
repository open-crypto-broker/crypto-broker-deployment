"""Checks of the DecryptData API: AES-GCM known-answer tests and decryption of OpenSSL results."""

import pytest

from checks.aes_gcm import PLAINTEXT, ROUND_TRIP_PLAINTEXT, kat_params, openssl_encrypt, random_input

pytestmark = pytest.mark.api("decrypt-data")


@pytest.mark.parametrize(("profile", "kat"), kat_params())
def test_decrypt_data(client, profile, kat):
    result = client.decrypt_data(profile, kat.key, kat.nonce, kat.aad, kat.tag, kat.ciphertext)

    assert result.plaintext == PLAINTEXT, "Decrypted plaintext does not match original"


@pytest.mark.parametrize(("profile", "kat"), kat_params())
def test_decrypts_openssl(client, profile, kat):
    inp = random_input(kat)
    ciphertext, tag = openssl_encrypt(inp, ROUND_TRIP_PLAINTEXT)

    result = client.decrypt_data(profile, inp.key, inp.nonce, inp.aad, tag, ciphertext)

    assert result.plaintext == ROUND_TRIP_PLAINTEXT, f"Decrypted plaintext does not match the OpenSSL input ({inp})"
