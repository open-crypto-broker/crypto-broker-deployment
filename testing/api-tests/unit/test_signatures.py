"""Unit tests of the ECDSA signature conversion of the sign-data and verify-data checks."""

import pytest

from checks.signatures import ECDSA_P384, ecdsa_der_to_raw, ecdsa_raw_to_der


def test_reference_signature_round_trip():
    der = ECDSA_P384.reference.read_bytes()

    raw = ecdsa_der_to_raw(der, 48)

    assert len(raw) == 96
    assert ecdsa_raw_to_der(raw) == der
    assert ECDSA_P384.reference_signature("raw") == raw
    assert ECDSA_P384.reference_signature("der") == der
    assert ECDSA_P384.openssl_signature(raw, "raw") == der


@pytest.mark.parametrize(
    ("raw", "der"),
    [
        # A leading zero byte keeps an INTEGER with the high bit set positive
        (bytes([0x80, 0x01]), bytes([0x30, 0x07, 0x02, 0x02, 0x00, 0x80, 0x02, 0x01, 0x01])),
        # Leading zero bytes of r and s are not encoded
        (bytes([0x00, 0x7F, 0x00, 0x00]), bytes([0x30, 0x06, 0x02, 0x01, 0x7F, 0x02, 0x01, 0x00])),
    ],
    ids=["high-bit", "leading-zeros"],
)
def test_integer_encoding(raw, der):
    assert ecdsa_raw_to_der(raw) == der
    assert ecdsa_der_to_raw(der, len(raw) // 2) == raw


def test_long_form_length():
    # P-521 signatures are longer than 127 bytes, so the SEQUENCE length needs the long form
    raw = bytes([0xFF]) * 132

    der = ecdsa_raw_to_der(raw)

    # Two INTEGERs of 2 + 67 bytes (66 bytes with a leading zero byte)
    assert der[:3] == bytes([0x30, 0x81, 138])
    assert ecdsa_der_to_raw(der, 66) == raw


@pytest.mark.parametrize(
    ("der", "message"),
    [
        pytest.param(b"", "expected DER tag 0x30", id="empty"),
        pytest.param(bytes([0x31, 0x00]), "expected DER tag 0x30", id="no-sequence"),
        pytest.param(bytes([0x30, 0x05, 0x02, 0x01, 0x01]), "truncated DER element", id="truncated"),
        pytest.param(bytes([0x30, 0x03, 0x02, 0x01, 0x01]), "expected DER tag 0x02", id="one-integer"),
        pytest.param(
            bytes([0x30, 0x06, 0x02, 0x01, 0x01, 0x02, 0x01, 0x01, 0x00]), "trailing bytes", id="trailing-bytes"
        ),
        pytest.param(
            bytes([0x30, 0x09, 0x02, 0x01, 0x01, 0x02, 0x01, 0x01, 0x02, 0x01, 0x01]),
            "more than two INTEGERs",
            id="three-integers",
        ),
    ],
)
def test_invalid_der_is_rejected(der, message):
    with pytest.raises(ValueError, match=message):
        ecdsa_der_to_raw(der, 1)
