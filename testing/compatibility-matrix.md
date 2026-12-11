# Clients Compatibility Matrix

Which profile signs which CSR with which CA certificate (SignCertificate), for the target 'main'. The expected outcome follows from the Subject and Issuer key constraints of the profile (testing/profiles/Profiles.yaml).

Legend: ✅ signed, ❌ rejected by the profile, ⚠️ differs from the expected outcome, - no result (client not tested, or the check failed before its outcome, see the JUnit XML)

## Go Client

### Profile "PQ-Default"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ |

### Profile "Default"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### Profile "KSA-MODERATE-2020"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### Profile "KSA-ADVANCED-2020"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### Profile "FIPS-140-3-128bit"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### Profile "FIPS-140-3-192bit"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### Profile "FIPS-140-3-256bit"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

## Js Client

### Profile "PQ-Default"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ |

### Profile "Default"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### Profile "KSA-MODERATE-2020"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### Profile "KSA-ADVANCED-2020"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### Profile "FIPS-140-3-128bit"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### Profile "FIPS-140-3-192bit"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### Profile "FIPS-140-3-256bit"

| Issuer↓ \ CSR➔ | CSR-RSA-2048 | CSR-RSA-3072 | CSR-RSA-4096 | CSR-RSA-8192 | CSR-RSA-15380 | CSR-NIST-SECP224R1 | CSR-NIST-SECP256R1 | CSR-NIST-SECP384R1 | CSR-NIST-SECP521R1 | CSR-ML-DSA-44 | CSR-ML-DSA-65 | CSR-ML-DSA-87 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TEST-CA-RSA-3072 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP256R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP384R1 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-NIST-SECP521R1 | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-65 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| TEST-CA-ML-DSA-87 | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
