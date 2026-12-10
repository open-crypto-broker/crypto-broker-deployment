"""Key format checks: which key files of testing/key-formats the clients accept or reject.

A check passes if the outcome (accepted, rejected by the client or by the server) matches
the expected one of checks/key_formats.py. The outcomes are rendered as the Markdown key
format matrix tmp/api-results/<target>/key-formats.md (see harness/report.py).
"""

from collections.abc import Callable
from typing import Literal

import pytest

from checks.key_formats import KeyFile, key_file_params
from checks.signatures import DATA
from harness.clients import CliClient, ClientError
from harness.report import ACCEPTED, REJECTED_BY_CLIENT, REJECTED_BY_SERVER, KeyFormatResult


@pytest.mark.api("sign-data")
@pytest.mark.parametrize("key", key_file_params(private=True))
def test_private_key_format(client, record_matrix_result, key):
    def sign() -> str | None:
        return client.sign_data(key.profile, key.path, DATA, "raw").signature

    check_key_format(record_matrix_result, client, "sign-data", key, sign)


@pytest.mark.api("verify-data")
@pytest.mark.parametrize("key", key_file_params(private=False))
def test_public_key_format(client, record_matrix_result, key):
    def verify() -> bool | None:
        return client.verify_data(key.profile, key.path, DATA, key.placeholder_signature, "raw").valid

    check_key_format(record_matrix_result, client, "verify-data", key, verify)


def check_key_format(
    record_matrix_result: Callable[[KeyFormatResult], None],
    client: CliClient,
    api: Literal["sign-data", "verify-data"],
    key: KeyFile,
    call: Callable[[], object],
) -> None:
    """Call the API with the key file; a response without error and with a result means that the key is accepted."""
    message = ""
    try:
        result = call()
    except ClientError as err:
        outcome = REJECTED_BY_SERVER if err.from_server else REJECTED_BY_CLIENT
        message = str(err)
    else:
        assert result is not None, "Client reported no error, but its response contains no result"
        outcome = ACCEPTED

    record_matrix_result(
        KeyFormatResult(
            key_file=key.path.name,
            description=key.variant.description,
            api=api,
            client=client.name,
            expected=key.variant.expected,
            outcome=outcome,
            message=message,
        )
    )

    assert outcome == key.variant.expected, (
        f"{key.variant.description} was {outcome}, expected: {key.variant.expected}"
        + (f" ({message})" if message else "")
    )
