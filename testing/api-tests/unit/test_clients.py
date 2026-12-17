"""Unit tests of the client adapters with captured CLI outputs (unit/fixtures).

The go-cli outputs and the js-cli outputs of health, sign-data, verify-data and of a
failed call were captured from real runs against the server of the main target. The other
js-cli outputs of successful calls were built with its client library, when js-cli could
not call the server: the response is decoded by the protobuf codec of the library and
printed with JSON.stringify, as the CLI does it.
"""

import subprocess
from pathlib import Path

import pytest

from harness import REPO_ROOT
from harness.apis import APIS
from harness.clients import CLIENTS, ClientError, GoClient, JsClient, health_status, json_lines, to_hex
from harness.targets import REPOS

FIXTURES = Path(__file__).parent / "fixtures"

CSR = Path("/certs/csr.csr")
CA_CERT = Path("/certs/ca-cert.pem")
CA_KEY = Path("/certs/ca-key.pem")
KEY = Path("/keys/rsa-3072.pem")

# Options of the CA key of sign-certificate and of the key of sign-data and verify-data
KEY_OPTIONS = {"go": ("--caKey", "--key"), "js": ("--keyFile", "--keyFile")}

# Deterministic RSA PKCS#1 v1.5 signature of the sign-data and verify-data fixtures (shortened)
SIGNATURE_START = "380af378720d0aad3e35d215750784129737f77938ae95403f5b5673e82e38cd"
SIGNATURE_END = "d19b8f89d53199ba335d"


@pytest.fixture
def cli(monkeypatch):
    """Let the adapters read a captured output instead of running the CLI; returns the CLI arguments of each call."""
    calls = []

    def capture(client_name, fixture, returncode=0):
        stdout = (FIXTURES / client_name / f"{fixture}.stdout").read_text()
        stderr_path = FIXTURES / client_name / f"{fixture}.stderr"
        stderr = stderr_path.read_text() if stderr_path.exists() else ""

        def run(argv, **kwargs):
            calls.append(argv[1:])
            return subprocess.CompletedProcess(argv, returncode, stdout, stderr)

        monkeypatch.setattr(subprocess, "run", run)
        return calls

    return capture


@pytest.mark.parametrize("client", [GoClient(), JsClient()], ids=["go", "js"])
class TestResults:
    def test_health(self, cli, client):
        calls = cli(client.name, "health")

        assert client.health().status == "SERVING"
        assert calls == [["health"]]

    def test_hash_data(self, cli, client):
        calls = cli(client.name, "hash-data")

        result = client.hash_data("KAT_SHA256", "Welcome CryptoBroker")

        assert result.hash_value == "4a9f3b5a0ad21b75c5cd6ed018167ad9771ad2662756e26f0437c9c7a7cee27a"
        assert result.descriptor == "KAT_SHA256|HashData|sha-256"
        assert calls == [["hash-data", "--profile=KAT_SHA256", "Welcome CryptoBroker"]]

    def test_encrypt_data(self, cli, client):
        calls = cli(client.name, "encrypt-data")

        result = client.encrypt_data("FIPS-140-3-128bit", "6b6579", "6e6f6e6365", "616164", "Welcome CryptoBroker")

        assert result.ciphertext == "b613ddebb18ad870a69185f1b1015662e3a9a08a"
        assert result.tag == "0e8a5ed855c3f96c2c35db398b714ffa"
        assert result.descriptor == "FIPS-140-3-128bit|EncryptData|aes-128-gcm"
        assert calls == [
            [
                "encrypt-data",
                "--profile=FIPS-140-3-128bit",
                "--keyRaw=6b6579",
                "--nonce=6e6f6e6365",
                "--aad=616164",
                "Welcome CryptoBroker",
            ]
        ]

    def test_decrypt_data(self, cli, client):
        calls = cli(client.name, "decrypt-data")

        result = client.decrypt_data("FIPS-140-3-128bit", "6b6579", "6e6f6e6365", "616164", "746167", "6369706865")

        assert result.plaintext == "Welcome CryptoBroker"
        assert calls == [
            [
                "decrypt-data",
                "--profile=FIPS-140-3-128bit",
                "--keyRaw=6b6579",
                "--nonce=6e6f6e6365",
                "--aad=616164",
                "--tag=746167",
                "6369706865",
            ]
        ]

    def test_sign_certificate(self, cli, client):
        calls = cli(client.name, "sign-certificate")

        result = client.sign_certificate("Default", CSR, CA_CERT, CA_KEY, subject="C=DE, CN=test")

        assert result.pem.startswith("-----BEGIN CERTIFICATE-----\n")
        assert result.pem.endswith("-----END CERTIFICATE-----\n")
        assert result.descriptor == "Default|SignCertificate|ecdsa-with-SHA512"
        assert calls == [
            [
                "sign-certificate",
                "--profile=Default",
                "--csr=/certs/csr.csr",
                "--caCert=/certs/ca-cert.pem",
                f"{KEY_OPTIONS[client.name][0]}=/certs/ca-key.pem",
                "--subject=C=DE, CN=test",
            ]
        ]

    def test_sign_certificate_without_subject(self, cli, client):
        calls = cli(client.name, "sign-certificate")

        client.sign_certificate("Default", CSR, CA_CERT, CA_KEY)

        assert not any(arg.startswith("--subject") for arg in calls[0])

    def test_sign_data(self, cli, client):
        calls = cli(client.name, "sign-data")

        result = client.sign_data("SIGN_RSA3072_SHA256", KEY, "payload\n", "der")

        assert len(result.signature) == 2 * 384
        assert result.signature.startswith(SIGNATURE_START)
        assert result.signature.endswith(SIGNATURE_END)
        assert result.descriptor == "SIGN_RSA3072_SHA256|SignData|rsa-with-sha-256"
        assert calls == [
            [
                "sign-data",
                "--profile=SIGN_RSA3072_SHA256",
                f"{KEY_OPTIONS[client.name][1]}=/keys/rsa-3072.pem",
                "--signature-format=der",
                "payload\n",
            ]
        ]

    def test_verify_data(self, cli, client):
        calls = cli(client.name, "verify-data")

        result = client.verify_data("SIGN_RSA3072_SHA256", KEY, "payload\n", "0a0b", "der")

        assert result.valid is True
        assert calls == [
            [
                "verify-data",
                "--profile=SIGN_RSA3072_SHA256",
                f"{KEY_OPTIONS[client.name][1]}=/keys/rsa-3072.pem",
                "--signature-format=der",
                "payload\n",
                "0a0b",
            ]
        ]

    def test_missing_values_are_none(self, cli, client):
        # The output of another command does not contain the expected values
        cli(client.name, "health")

        hash_result = client.hash_data("KAT_SHA256", "data")
        assert (hash_result.hash_value, hash_result.descriptor) == (None, None)
        assert client.encrypt_data("p", "k", "n", "a", "data").ciphertext is None
        assert client.decrypt_data("p", "k", "n", "a", "t", "c").plaintext is None
        assert client.sign_certificate("p", CSR, CA_CERT, CA_KEY).pem is None
        sign_result = client.sign_data("p", KEY, "data", "raw")
        assert (sign_result.signature, sign_result.descriptor) == (None, None)
        assert client.verify_data("p", KEY, "data", "0a0b", "raw").valid is None


class TestErrors:
    def test_go_reports_the_panic_message(self, cli):
        cli("go", "hash-data-error", returncode=2)

        with pytest.raises(ClientError) as err:
            GoClient().hash_data("DoesNotExist", "data")

        assert str(err.value) == (
            "hash-data failed: rpc error: code = InvalidArgument desc = something went wrong while hashing data: "
            "could not retrieve profile, err: there is no profile: DoesNotExist"
        )

    def test_js_reports_the_error_log_message(self, cli):
        cli("js", "hash-data-error", returncode=1)

        with pytest.raises(ClientError) as err:
            JsClient().hash_data("KAT_SHA256", "data")

        assert str(err.value) == "hash-data failed: 12 UNIMPLEMENTED: unknown service CryptoBroker.CryptoGrpc"

    @pytest.mark.parametrize(
        ("message", "from_server"),
        [
            ("sign-data failed: rpc error: code = InvalidArgument desc = could not parse private key", True),
            ("sign-data failed: 3 INVALID_ARGUMENT: could not parse private key", True),
            ("hash-data failed: 12 UNIMPLEMENTED: unknown service CryptoBroker.CryptoGrpc", True),
            ("sign-data failed: private key PEM must use the PRIVATE KEY label", False),
            ("sign-data failed: Unsupported Key: The key must be an unencrypted PKCS#8 private key!", False),
            ("health failed: exit code 3", False),
        ],
    )
    def test_server_errors_are_distinguished_from_client_errors(self, message, from_server):
        assert ClientError(message).from_server is from_server

    @pytest.mark.parametrize("client", [GoClient(), JsClient()], ids=["go", "js"])
    def test_exit_code_without_message(self, cli, client):
        # Neither a panic nor an error log line
        cli(client.name, "health", returncode=3)

        with pytest.raises(ClientError, match=r"^health failed: exit code 3$"):
            client.health()

    def test_timeout(self, monkeypatch):
        def run(argv, timeout, **kwargs):
            raise subprocess.TimeoutExpired(argv, timeout)

        monkeypatch.setattr(subprocess, "run", run)

        with pytest.raises(ClientError, match=r"^health failed: no response within 1.5 s$"):
            GoClient(timeout=1.5).health()


def test_json_lines_ignores_other_output():
    output = '{"a": 1}\nplain text\n{\n  "pretty": true\n}\n[1, 2]\n{"b": 2}\n{broken\n'

    assert json_lines(output) == [{"a": 1}, {"b": 2}]


def test_to_hex():
    assert to_hex({"type": "Buffer", "data": [0, 15, 255]}) == "000fff"
    assert to_hex({"type": "Buffer", "data": []}) == ""
    assert to_hex({"type": "Buffer", "data": [256]}) is None
    assert to_hex({"0": 1}) is None
    assert to_hex("00ff") is None
    assert to_hex(None) is None


def test_health_status():
    assert health_status("SERVING") == "SERVING"
    assert health_status(1) == "SERVING"
    assert health_status(2) == "NOT_SERVING"
    assert health_status(42) == "42"
    assert health_status(None) is None


def test_clients_belong_to_known_repos_and_apis():
    for name, client in CLIENTS.items():
        assert client.name == name
        assert client.repo in REPOS
        assert client.supported_apis <= set(APIS)
    assert list(CLIENTS) == ["go", "js"]
    assert GoClient().path == REPO_ROOT / "crypto-broker-cli-go" / "bin" / "go-client-cli"
    assert JsClient().path == REPO_ROOT / "crypto-broker-cli-js" / "bin" / "js-client-cli"
