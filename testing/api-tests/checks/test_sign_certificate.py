"""Checks of the SignCertificate API."""

import pytest

from harness import REPO_ROOT

pytestmark = pytest.mark.api("sign-certificate")

CA_DIR = REPO_ROOT / "testing" / "certificates" / "test-ca"
CSR_DIR = REPO_ROOT / "testing" / "certificates" / "test-csr"

# Custom subject requested from the server, and how OpenSSL prints it
SUBJECT = "C=DE, O=Test Org, OU=Test Certificate Service, OU=Dev, OU=Staging-certificate-service, L=test, CN=test"
EXPECTED_SUBJECT = "/C=DE/O=Test Org/OU=Test Certificate Service/OU=Dev/OU=Staging-certificate-service/L=test/CN=test"


@pytest.mark.parametrize(
    ("profile", "csr", "issuer", "algorithm"),
    [
        pytest.param(
            "Default",
            "csr-nist-secp384r1",
            "test-CA-nist-secp521r1",
            "ecdsa-with-SHA512",
            id="Default/csr-nist-secp384r1/test-CA-nist-secp521r1",
        ),
        pytest.param(
            "PQ-Default",
            "csr-ml-dsa-65",
            "test-CA-ml-dsa-87",
            "ML-DSA-87",
            id="PQ-Default/csr-ml-dsa-65/test-CA-ml-dsa-87",
        ),
    ],
)
def test_sign_certificate(client, openssl, openssl_ml_dsa, tmp_path, profile, csr, issuer, algorithm):
    if "ml-dsa" in issuer and not openssl_ml_dsa:
        pytest.skip("OpenSSL supports ML-DSA only from version 3.5 on and cannot verify the certificate")
    ca_cert = CA_DIR / f"cert-{issuer}.pem"
    result = client.sign_certificate(
        profile,
        csr=CSR_DIR / f"{csr}.csr",
        ca_cert=ca_cert,
        ca_key=CA_DIR / f"{issuer}.pem",
        subject=SUBJECT,
    )

    assert result.pem, "Response contains no signed certificate"
    assert "BEGIN CERTIFICATE" in result.pem, "Response contains no PEM certificate"
    certificate = tmp_path / "certificate.pem"
    certificate.write_text(result.pem)

    verify = openssl("verify", "-CAfile", ca_cert, certificate)
    assert verify.returncode == 0, f"Signed certificate does not verify against the issuing CA: {verify.stderr.strip()}"

    subject = openssl("x509", "-in", certificate, "-noout", "-subject", "-nameopt", "compat").stdout.strip()
    assert subject == f"subject={EXPECTED_SUBJECT}", "Subject mismatch"

    assert result.descriptor == f"{profile}|SignCertificate|{algorithm}", "Descriptor mismatch"
