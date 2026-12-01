"""Checks of the HashData API: SHA-2 and SHA-3 known-answer tests."""

import pytest

pytestmark = pytest.mark.api("hash-data")

# Input of the known-answer tests (without quotes): "Welcome CryptoBroker"
DATA = "Welcome CryptoBroker"

# Test profile (testing/profiles), its hash algorithm and the expected hash value
KATS = [
    pytest.param(
        "KAT_SHA256",
        "sha-256",
        "4a9f3b5a0ad21b75c5cd6ed018167ad9771ad2662756e26f0437c9c7a7cee27a",
        id="KAT_SHA256",
    ),
    pytest.param(
        "KAT_SHA384",
        "sha-384",
        "b4bba0f7db27f690f11f795f969a539cbf1eee03282979ec1c341a73d66f2316bd180bf8bc1c1fe73cb7684e6073c079",
        id="KAT_SHA384",
    ),
    pytest.param(
        "KAT_SHA512",
        "sha-512",
        "0d1d495b4dd049d07274d3e4b490dd24136315d4d8bfd83208b48213a0cd57cf"
        "a3b2ca3ab2f66cba900de28a5d4ddc4c56d116f518f2a12503c8a9bbe378577a",
        id="KAT_SHA512",
    ),
    pytest.param(
        "KAT_SHA3_256",
        "sha3-256",
        "dbb1a7578253838e60705e19f7f3efc384320515b1398ce7358c12307077c0fe",
        id="KAT_SHA3_256",
    ),
    pytest.param(
        "KAT_SHA3_384",
        "sha3-384",
        "dfeb2499281d6fd2bf5c6b85d20602d82303b66ad5b6464e68fe680ca67360c317a5c4514c3f5365c71cd557144397e6",
        id="KAT_SHA3_384",
    ),
    pytest.param(
        "KAT_SHA3_512",
        "sha3-512",
        "14894112f30f982c01e1de386ee9ca60bff70469d9fd249a5f9fbfc66a29c37c"
        "76b3fb15c294a6b6d3a1609fa59ca14194e2bc9da16610fa7f1a10dad38d628e",
        id="KAT_SHA3_512",
    ),
]


@pytest.mark.parametrize(("profile", "algorithm", "expected_hash"), KATS)
def test_hash_data(client, profile, algorithm, expected_hash):
    result = client.hash_data(profile, DATA)

    assert result.hash_value == expected_hash, "Hash value does not match expected KAT"
    assert result.descriptor == f"{profile}|HashData|{algorithm}", "Descriptor mismatch"
