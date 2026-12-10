"""Checks of the Health API."""

import pytest

pytestmark = pytest.mark.api("health")


def test_health(client):
    status = client.health().status
    assert status == "SERVING", f"Crypto Broker server is not healthy (status: {status})"
