import os
import ssl

import pytest

from dynatrace.http_client import HttpClient

TEST_CA_PATH = os.path.join(os.path.dirname(__file__), "mock_data", "test_ca.pem")


def test_verification_enabled_by_default():
    client = HttpClient("https://example.com", "token")
    assert client.session.verify is True


def test_verification_can_be_disabled():
    client = HttpClient("https://example.com", "token", verify_ssl=False)
    assert client.session.verify is False


def test_additional_ca_is_trusted_on_top_of_defaults():
    default_count = len(ssl.create_default_context().get_ca_certs())
    client = HttpClient("https://example.com", "token", ca_certs=TEST_CA_PATH)
    context = client.session.get_adapter("https://example.com").ssl_context
    assert client.session.verify is True
    assert len(context.get_ca_certs()) == default_count + 1


def test_ca_certs_with_verification_disabled_is_rejected():
    with pytest.raises(ValueError):
        HttpClient("https://example.com", "token", verify_ssl=False, ca_certs=TEST_CA_PATH)
