"""Unit tests of the key format fixtures (checks/key_formats.py)."""

from pathlib import Path

import pytest

from checks.key_formats import KEY_FORMAT_DIR, PROFILES, VARIANTS, key_file, key_files
from harness.report import ACCEPTED


def test_every_key_file_has_a_known_variant():
    # key_file raises for a file that is not described in checks/key_formats.py
    keys = [key_file(path) for path in sorted(KEY_FORMAT_DIR.iterdir())]

    assert len(keys) == len(key_files(private=True)) + len(key_files(private=False))
    for algorithm in PROFILES:
        accepted = {key.path.name for key in keys if key.algorithm == algorithm and key.variant.expected == ACCEPTED}
        assert {f"{algorithm}-pkcs8.pem", f"{algorithm}-spki.der"} <= accepted


def test_key_file_resolves_algorithm_and_variant():
    key = key_file(Path("/keys/ml-dsa-65-pkcs8-two-blocks.pem"))

    assert key.algorithm == "ml-dsa-65"
    assert key.profile == "SIGN_MLDSA65"
    assert key.variant == VARIANTS["pkcs8-two-blocks.pem"]
    assert len(bytes.fromhex(key.placeholder_signature)) == 3309


@pytest.mark.parametrize("name", ["ec-P-256-pkcs8.pem", "rsa-3072-pkcs12.p12", "rsa-3072.pem"])
def test_unknown_key_file_is_rejected(name):
    with pytest.raises(ValueError, match="unknown key algorithm or variant"):
        key_file(Path(name))
