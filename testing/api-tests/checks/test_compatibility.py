"""Compatibility checks of the SignCertificate API: every profile with every CA and CSR.

A check passes if the CSR is signed or rejected as the key constraints of the profile
expect (checks/compatibility.py); a signed certificate must verify against its CA.
The outcomes are rendered as the Markdown matrix tmp/api-results/<target>/compatibility-matrix.md
(see harness/report.py).
"""

import pytest

from checks.compatibility import CA_DIR, CSR_DIR, compatibility_params
from harness.clients import ClientError
from harness.report import REJECTED_BY_CLIENT, REJECTED_BY_SERVER, SIGNED, CompatibilityResult

pytestmark = pytest.mark.api("sign-certificate")


@pytest.mark.parametrize(("profile", "issuer", "csr", "expected"), compatibility_params())
def test_compatibility(client, openssl, openssl_ml_dsa, tmp_path, record_matrix_result, profile, issuer, csr, expected):
    ca_cert = CA_DIR / f"cert-{issuer}.pem"
    message = ""
    unverified = False
    try:
        result = client.sign_certificate(
            profile, csr=CSR_DIR / f"{csr}.csr", ca_cert=ca_cert, ca_key=CA_DIR / f"{issuer}.pem"
        )
    except ClientError as err:
        outcome = REJECTED_BY_SERVER if err.from_server else REJECTED_BY_CLIENT
        message = str(err)
    else:
        assert result.pem, "Response contains no signed certificate"
        certificate = tmp_path / "certificate.pem"
        certificate.write_text(result.pem)
        # OpenSSL supports ML-DSA only from version 3.5 onwards; the outcome is still recorded and compared
        unverified = "ml-dsa" in issuer and not openssl_ml_dsa
        if not unverified:
            verify = openssl("verify", "-CAfile", ca_cert, certificate)
            assert verify.returncode == 0, f"Signed certificate does not verify against the CA: {verify.stderr.strip()}"
        outcome = SIGNED

    record_matrix_result(
        CompatibilityResult(
            profile=profile,
            issuer=issuer,
            csr=csr,
            client=client.name,
            expected=expected,
            outcome=outcome,
            message=message,
        )
    )
    assert outcome == expected, f"CSR was {outcome}, expected: {expected}" + (f" ({message})" if message else "")
    if unverified:
        pytest.skip("Signed as expected, but OpenSSL < 3.5 cannot verify the ML-DSA certificate")
