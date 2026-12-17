"""Checks of the EncryptData API: AES-GCM known-answer tests and decryption of the results with OpenSSL."""

import pytest
from cryptography.exceptions import InvalidTag

from checks.aes_gcm import PLAINTEXT, ROUND_TRIP_PLAINTEXT, kat_params, openssl_decrypt, random_input

pytestmark = pytest.mark.api("encrypt-data")


@pytest.mark.parametrize(("profile", "kat"), kat_params())
def test_encrypt_data(client, profile, kat):
    result = client.encrypt_data(profile, kat.key, kat.nonce, kat.aad, PLAINTEXT)

    assert result.ciphertext == kat.ciphertext, "Ciphertext does not match expected KAT"
    assert result.tag == kat.tag, "Authentication tag does not match expected KAT"
    assert result.descriptor == f"{profile}|EncryptData|{kat.algorithm}", "Descriptor mismatch"


@pytest.mark.parametrize(("profile", "kat"), kat_params())
def test_openssl_decrypts(client, profile, kat):
    inp = random_input(kat)
    result = client.encrypt_data(profile, inp.key, inp.nonce, inp.aad, ROUND_TRIP_PLAINTEXT)

    try:
        plaintext = openssl_decrypt(inp, result.ciphertext, result.tag)
    except InvalidTag:
        pytest.fail(f"OpenSSL rejects the authentication tag of the broker ({inp})")
    assert plaintext == ROUND_TRIP_PLAINTEXT, f"OpenSSL decrypts another plaintext ({inp})"
