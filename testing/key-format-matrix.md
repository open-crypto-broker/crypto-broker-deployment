# Key Format Matrix

Key files of testing/key-formats sent by the clients to the server of target 'main'. Private keys are checked with sign-data, public keys and certificates with verify-data.

Keys are sent as DER only: the client library must reject PEM input that is not a single PRIVATE KEY or PUBLIC KEY block, the server must reject invalid DER.

Legend: ✅ accepted, ❌ rejected by the client library or the server, ⚠️ differs from the expected outcome, - no result (client not tested, or the check failed before its outcome, see the JUnit XML)

| Key file | Format | API | Expected | go | js |
| --- | --- | --- | :---: | :---: | :---: |
| ec-P-384-certificate.der | X.509 certificate, DER | verify-data | ❌ server | ❌ server | ❌ server |
| ec-P-384-certificate.pem | X.509 certificate, PEM | verify-data | ❌ client | ❌ client | ⚠️ ❌ server |
| ec-P-384-pkcs8-encrypted.pem | Encrypted PKCS#8, PEM | sign-data | ❌ client | ❌ client | ❌ client |
| ec-P-384-pkcs8-trailing-bytes.der | PKCS#8, DER with trailing bytes | sign-data | ❌ server | ❌ server | ❌ server |
| ec-P-384-pkcs8-two-blocks.pem | PKCS#8, PEM with two blocks | sign-data | ❌ client | ❌ client | ⚠️ ❌ server |
| ec-P-384-pkcs8-v2.der | PKCS#8 v2 (OneAsymmetricKey) with public key, DER | sign-data | ✅ | ✅ | ✅ |
| ec-P-384-pkcs8-v2.pem | PKCS#8 v2 (OneAsymmetricKey) with public key, PEM | sign-data | ✅ | ✅ | ✅ |
| ec-P-384-pkcs8-wrong-label.pem | PKCS#8, PEM with label UNKNOWN PRIVATE KEY | sign-data | ❌ client | ❌ client | ❌ client |
| ec-P-384-pkcs8.der | PKCS#8, DER | sign-data | ✅ | ✅ | ✅ |
| ec-P-384-pkcs8.pem | PKCS#8, PEM | sign-data | ✅ | ✅ | ✅ |
| ec-P-384-sec1-as-pkcs8.pem | SEC1 in a PRIVATE KEY PEM block | sign-data | ❌ server | ❌ server | ❌ server |
| ec-P-384-sec1-encrypted.pem | Encrypted SEC1, PEM | sign-data | ❌ client | ❌ client | ⚠️ ❌ server |
| ec-P-384-sec1-with-params.pem | SEC1, PEM with EC PARAMETERS block | sign-data | ❌ client | ❌ client | ⚠️ ❌ server |
| ec-P-384-sec1.der | SEC1, DER | sign-data | ❌ server | ❌ server | ❌ server |
| ec-P-384-sec1.pem | SEC1, PEM | sign-data | ❌ client | ❌ client | ❌ client |
| ec-P-384-spki-trailing-bytes.der | SPKI, DER with trailing bytes | verify-data | ❌ server | ❌ server | ❌ server |
| ec-P-384-spki-two-blocks.pem | SPKI, PEM with two blocks | verify-data | ❌ client | ❌ client | ⚠️ ❌ server |
| ec-P-384-spki-wrong-label.pem | SPKI, PEM with label UNKNOWN PUBLIC KEY | verify-data | ❌ client | ❌ client | ❌ client |
| ec-P-384-spki.der | SPKI, DER | verify-data | ✅ | ✅ | ✅ |
| ec-P-384-spki.pem | SPKI, PEM | verify-data | ✅ | ✅ | ✅ |
| ml-dsa-65-certificate.der | X.509 certificate, DER | verify-data | ❌ server | ❌ server | ❌ server |
| ml-dsa-65-certificate.pem | X.509 certificate, PEM | verify-data | ❌ client | ❌ client | ⚠️ ❌ server |
| ml-dsa-65-combined.der | PKCS#8 with seed and expanded key, DER | sign-data | ❌ server | ❌ server | ❌ server |
| ml-dsa-65-combined.pem | PKCS#8 with seed and expanded key, PEM | sign-data | ❌ server | ❌ server | ❌ server |
| ml-dsa-65-expanded.der | PKCS#8 with expanded key only, DER | sign-data | ❌ server | ❌ server | ❌ server |
| ml-dsa-65-expanded.pem | PKCS#8 with expanded key only, PEM | sign-data | ❌ server | ❌ server | ❌ server |
| ml-dsa-65-pkcs8-encrypted.pem | Encrypted PKCS#8, PEM | sign-data | ❌ client | ❌ client | ❌ client |
| ml-dsa-65-pkcs8-trailing-bytes.der | PKCS#8, DER with trailing bytes | sign-data | ❌ server | ❌ server | ❌ server |
| ml-dsa-65-pkcs8-two-blocks.pem | PKCS#8, PEM with two blocks | sign-data | ❌ client | ❌ client | ⚠️ ❌ server |
| ml-dsa-65-pkcs8-v2.der | PKCS#8 v2 (OneAsymmetricKey) with public key, DER | sign-data | ✅ | ✅ | ✅ |
| ml-dsa-65-pkcs8-v2.pem | PKCS#8 v2 (OneAsymmetricKey) with public key, PEM | sign-data | ✅ | ✅ | ✅ |
| ml-dsa-65-pkcs8-wrong-label.pem | PKCS#8, PEM with label UNKNOWN PRIVATE KEY | sign-data | ❌ client | ❌ client | ❌ client |
| ml-dsa-65-pkcs8.der | PKCS#8, DER | sign-data | ✅ | ✅ | ✅ |
| ml-dsa-65-pkcs8.pem | PKCS#8, PEM | sign-data | ✅ | ✅ | ✅ |
| ml-dsa-65-spki-trailing-bytes.der | SPKI, DER with trailing bytes | verify-data | ❌ server | ❌ server | ❌ server |
| ml-dsa-65-spki-two-blocks.pem | SPKI, PEM with two blocks | verify-data | ❌ client | ❌ client | ⚠️ ❌ server |
| ml-dsa-65-spki-wrong-label.pem | SPKI, PEM with label UNKNOWN PUBLIC KEY | verify-data | ❌ client | ❌ client | ❌ client |
| ml-dsa-65-spki.der | SPKI, DER | verify-data | ✅ | ✅ | ✅ |
| ml-dsa-65-spki.pem | SPKI, PEM | verify-data | ✅ | ✅ | ✅ |
| rsa-3072-certificate.der | X.509 certificate, DER | verify-data | ❌ server | ❌ server | ❌ server |
| rsa-3072-certificate.pem | X.509 certificate, PEM | verify-data | ❌ client | ❌ client | ⚠️ ❌ server |
| rsa-3072-pkcs1-as-pkcs8.pem | PKCS#1 in a PRIVATE KEY PEM block | sign-data | ❌ server | ❌ server | ❌ server |
| rsa-3072-pkcs1-encrypted.pem | Encrypted PKCS#1, PEM | sign-data | ❌ client | ❌ client | ⚠️ ❌ server |
| rsa-3072-pkcs1-public.der | PKCS#1 public key, DER | verify-data | ❌ server | ❌ server | ❌ server |
| rsa-3072-pkcs1-public.pem | PKCS#1 public key, PEM | verify-data | ❌ client | ❌ client | ❌ client |
| rsa-3072-pkcs1.der | PKCS#1, DER | sign-data | ❌ server | ❌ server | ❌ server |
| rsa-3072-pkcs1.pem | PKCS#1, PEM | sign-data | ❌ client | ❌ client | ❌ client |
| rsa-3072-pkcs8-encrypted.pem | Encrypted PKCS#8, PEM | sign-data | ❌ client | ❌ client | ❌ client |
| rsa-3072-pkcs8-trailing-bytes.der | PKCS#8, DER with trailing bytes | sign-data | ❌ server | ❌ server | ❌ server |
| rsa-3072-pkcs8-two-blocks.pem | PKCS#8, PEM with two blocks | sign-data | ❌ client | ❌ client | ⚠️ ❌ server |
| rsa-3072-pkcs8-v2.der | PKCS#8 v2 (OneAsymmetricKey) with public key, DER | sign-data | ✅ | ✅ | ✅ |
| rsa-3072-pkcs8-v2.pem | PKCS#8 v2 (OneAsymmetricKey) with public key, PEM | sign-data | ✅ | ✅ | ✅ |
| rsa-3072-pkcs8-wrong-label.pem | PKCS#8, PEM with label UNKNOWN PRIVATE KEY | sign-data | ❌ client | ❌ client | ❌ client |
| rsa-3072-pkcs8.der | PKCS#8, DER | sign-data | ✅ | ✅ | ✅ |
| rsa-3072-pkcs8.pem | PKCS#8, PEM | sign-data | ✅ | ✅ | ✅ |
| rsa-3072-spki-trailing-bytes.der | SPKI, DER with trailing bytes | verify-data | ❌ server | ❌ server | ❌ server |
| rsa-3072-spki-two-blocks.pem | SPKI, PEM with two blocks | verify-data | ❌ client | ❌ client | ⚠️ ❌ server |
| rsa-3072-spki-wrong-label.pem | SPKI, PEM with label UNKNOWN PUBLIC KEY | verify-data | ❌ client | ❌ client | ❌ client |
| rsa-3072-spki.der | SPKI, DER | verify-data | ✅ | ✅ | ✅ |
| rsa-3072-spki.pem | SPKI, PEM | verify-data | ✅ | ✅ | ✅ |

## Rejection Messages

| Key file | Client | Message |
| --- | --- | --- |
| ec-P-384-certificate.der | go | `verify-data failed: could not verify data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (6 vs {class:2 tag:0 length:3 isCompound:t...` |
| ec-P-384-certificate.der | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (6 vs {class:2 tag:0 length:3 isCompound:true}) {optional:false explicit:false application:false private:fal...` |
| ec-P-384-certificate.pem | go | `verify-data failed: could not verify data through Crypto Broker: public key PEM must use the PUBLIC KEY label` |
| ec-P-384-certificate.pem | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (16 vs {class:0 tag:13 length:45 isCompound:true}) {optional:false explicit:false application:false private:...` |
| ec-P-384-pkcs8-encrypted.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key PEM must use the PRIVATE KEY label; convert the key to unencrypted PKCS#8` |
| ec-P-384-pkcs8-encrypted.pem | js | `sign-data failed: Unsupported Key: The key must be an unencrypted PKCS#8 private key!` |
| ec-P-384-pkcs8-trailing-bytes.der | go | `sign-data failed: could not sign data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while signing data: could not parse private key: key must be PKCS#8 DER without trailing data` |
| ec-P-384-pkcs8-trailing-bytes.der | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse private key: key must be PKCS#8 DER without trailing data` |
| ec-P-384-pkcs8-two-blocks.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key must be a single PKCS#8 PEM block` |
| ec-P-384-pkcs8-two-blocks.pem | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse private key: key must be PKCS#8 DER without trailing data` |
| ec-P-384-pkcs8-wrong-label.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key PEM must use the PRIVATE KEY label; convert the key to unencrypted PKCS#8` |
| ec-P-384-pkcs8-wrong-label.pem | js | `sign-data failed: Unsupported Key: The key must be an unencrypted PKCS#8 private key!` |
| ec-P-384-sec1-as-pkcs8.pem | go | `sign-data failed: could not sign data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while signing data: could not parse private key: key must be PKCS#8 DER: x509: failed to parse private key (use ParseECPrivateKey instead for this key format)` |
| ec-P-384-sec1-as-pkcs8.pem | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse private key: key must be PKCS#8 DER: x509: failed to parse private key (use ParseECPrivateKey instead for this key format)` |
| ec-P-384-sec1-encrypted.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key PEM must use the PRIVATE KEY label; convert the key to unencrypted PKCS#8` |
| ec-P-384-sec1-encrypted.pem | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse private key: key must be PKCS#8 DER without trailing data` |
| ec-P-384-sec1-with-params.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key must be a single PKCS#8 PEM block` |
| ec-P-384-sec1-with-params.pem | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse private key: key must be PKCS#8 DER without trailing data` |
| ec-P-384-sec1.der | go | `sign-data failed: could not sign data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while signing data: could not parse private key: key must be PKCS#8 DER: x509: failed to parse private key (use ParseECPrivateKey instead for this key format)` |
| ec-P-384-sec1.der | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse private key: key must be PKCS#8 DER: x509: failed to parse private key (use ParseECPrivateKey instead for this key format)` |
| ec-P-384-sec1.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key PEM must use the PRIVATE KEY label; convert the key to unencrypted PKCS#8` |
| ec-P-384-sec1.pem | js | `sign-data failed: Unsupported Key: The key must be an unencrypted PKCS#8 private key!` |
| ec-P-384-spki-trailing-bytes.der | go | `verify-data failed: could not verify data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: x509: trailing data after ASN.1 of public-key` |
| ec-P-384-spki-trailing-bytes.der | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: x509: trailing data after ASN.1 of public-key` |
| ec-P-384-spki-two-blocks.pem | go | `verify-data failed: could not verify data through Crypto Broker: public key must be a single SubjectPublicKeyInfo PEM block` |
| ec-P-384-spki-two-blocks.pem | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (16 vs {class:0 tag:13 length:45 isCompound:true}) {optional:false explicit:false application:false private:...` |
| ec-P-384-spki-wrong-label.pem | go | `verify-data failed: could not verify data through Crypto Broker: public key PEM must use the PUBLIC KEY label` |
| ec-P-384-spki-wrong-label.pem | js | `verify-data failed: Unsupported Key: The key must be a SubjectPublicKeyInfo (SPKI) public key!` |
| ml-dsa-65-certificate.der | go | `verify-data failed: could not verify data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while verifying data: could not parse ML-DSA public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (6 vs {class:2 tag:0 length:3 isCom...` |
| ml-dsa-65-certificate.der | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse ML-DSA public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (6 vs {class:2 tag:0 length:3 isCompound:true}) {optional:false explicit:false application:false priv...` |
| ml-dsa-65-certificate.pem | go | `verify-data failed: could not verify data through Crypto Broker: public key PEM must use the PUBLIC KEY label` |
| ml-dsa-65-certificate.pem | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse ML-DSA public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (16 vs {class:0 tag:13 length:45 isCompound:true}) {optional:false explicit:false application:false p...` |
| ml-dsa-65-combined.der | go | `sign-data failed: could not sign data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while signing data: could not parse ML-DSA private key: key must be PKCS#8 DER: x509: ML-DSA private keys with both seed and expanded key are not supported, use e.g. "openssl...` |
| ml-dsa-65-combined.der | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse ML-DSA private key: key must be PKCS#8 DER: x509: ML-DSA private keys with both seed and expanded key are not supported, use e.g. "openssl pkey -provparam ml-dsa.output_formats=seed-only" to convert to ...` |
| ml-dsa-65-combined.pem | go | `sign-data failed: could not sign data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while signing data: could not parse ML-DSA private key: key must be PKCS#8 DER: x509: ML-DSA private keys with both seed and expanded key are not supported, use e.g. "openssl...` |
| ml-dsa-65-combined.pem | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse ML-DSA private key: key must be PKCS#8 DER: x509: ML-DSA private keys with both seed and expanded key are not supported, use e.g. "openssl pkey -provparam ml-dsa.output_formats=seed-only" to convert to ...` |
| ml-dsa-65-expanded.der | go | `sign-data failed: could not sign data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while signing data: could not parse ML-DSA private key: key must be PKCS#8 DER: x509: semi-expanded ML-DSA private keys without seed are not supported` |
| ml-dsa-65-expanded.der | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse ML-DSA private key: key must be PKCS#8 DER: x509: semi-expanded ML-DSA private keys without seed are not supported` |
| ml-dsa-65-expanded.pem | go | `sign-data failed: could not sign data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while signing data: could not parse ML-DSA private key: key must be PKCS#8 DER: x509: semi-expanded ML-DSA private keys without seed are not supported` |
| ml-dsa-65-expanded.pem | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse ML-DSA private key: key must be PKCS#8 DER: x509: semi-expanded ML-DSA private keys without seed are not supported` |
| ml-dsa-65-pkcs8-encrypted.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key PEM must use the PRIVATE KEY label; convert the key to unencrypted PKCS#8` |
| ml-dsa-65-pkcs8-encrypted.pem | js | `sign-data failed: Unsupported Key: The key must be an unencrypted PKCS#8 private key!` |
| ml-dsa-65-pkcs8-trailing-bytes.der | go | `sign-data failed: could not sign data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while signing data: could not parse ML-DSA private key: key must be PKCS#8 DER without trailing data` |
| ml-dsa-65-pkcs8-trailing-bytes.der | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse ML-DSA private key: key must be PKCS#8 DER without trailing data` |
| ml-dsa-65-pkcs8-two-blocks.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key must be a single PKCS#8 PEM block` |
| ml-dsa-65-pkcs8-two-blocks.pem | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse ML-DSA private key: key must be PKCS#8 DER without trailing data` |
| ml-dsa-65-pkcs8-wrong-label.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key PEM must use the PRIVATE KEY label; convert the key to unencrypted PKCS#8` |
| ml-dsa-65-pkcs8-wrong-label.pem | js | `sign-data failed: Unsupported Key: The key must be an unencrypted PKCS#8 private key!` |
| ml-dsa-65-spki-trailing-bytes.der | go | `verify-data failed: could not verify data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while verifying data: could not parse ML-DSA public key: key must be SubjectPublicKeyInfo DER: x509: trailing data after ASN.1 of public-key` |
| ml-dsa-65-spki-trailing-bytes.der | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse ML-DSA public key: key must be SubjectPublicKeyInfo DER: x509: trailing data after ASN.1 of public-key` |
| ml-dsa-65-spki-two-blocks.pem | go | `verify-data failed: could not verify data through Crypto Broker: public key must be a single SubjectPublicKeyInfo PEM block` |
| ml-dsa-65-spki-two-blocks.pem | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse ML-DSA public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (16 vs {class:0 tag:13 length:45 isCompound:true}) {optional:false explicit:false application:false p...` |
| ml-dsa-65-spki-wrong-label.pem | go | `verify-data failed: could not verify data through Crypto Broker: public key PEM must use the PUBLIC KEY label` |
| ml-dsa-65-spki-wrong-label.pem | js | `verify-data failed: Unsupported Key: The key must be a SubjectPublicKeyInfo (SPKI) public key!` |
| rsa-3072-certificate.der | go | `verify-data failed: could not verify data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (6 vs {class:2 tag:0 length:3 isCompound:t...` |
| rsa-3072-certificate.der | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (6 vs {class:2 tag:0 length:3 isCompound:true}) {optional:false explicit:false application:false private:fal...` |
| rsa-3072-certificate.pem | go | `verify-data failed: could not verify data through Crypto Broker: public key PEM must use the PUBLIC KEY label` |
| rsa-3072-certificate.pem | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (16 vs {class:0 tag:13 length:45 isCompound:true}) {optional:false explicit:false application:false private:...` |
| rsa-3072-pkcs1-as-pkcs8.pem | go | `sign-data failed: could not sign data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while signing data: could not parse private key: key must be PKCS#8 DER: x509: failed to parse private key (use ParsePKCS1PrivateKey instead for this key format)` |
| rsa-3072-pkcs1-as-pkcs8.pem | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse private key: key must be PKCS#8 DER: x509: failed to parse private key (use ParsePKCS1PrivateKey instead for this key format)` |
| rsa-3072-pkcs1-encrypted.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key PEM must use the PRIVATE KEY label; convert the key to unencrypted PKCS#8` |
| rsa-3072-pkcs1-encrypted.pem | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse private key: key must be PKCS#8 DER without trailing data` |
| rsa-3072-pkcs1-public.der | go | `verify-data failed: could not verify data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: x509: failed to parse public key (use ParsePKCS1PublicKey instead for this key for...` |
| rsa-3072-pkcs1-public.der | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: x509: failed to parse public key (use ParsePKCS1PublicKey instead for this key format)` |
| rsa-3072-pkcs1-public.pem | go | `verify-data failed: could not verify data through Crypto Broker: public key PEM must use the PUBLIC KEY label` |
| rsa-3072-pkcs1-public.pem | js | `verify-data failed: Unsupported Key: The key must be a SubjectPublicKeyInfo (SPKI) public key!` |
| rsa-3072-pkcs1.der | go | `sign-data failed: could not sign data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while signing data: could not parse private key: key must be PKCS#8 DER: x509: failed to parse private key (use ParsePKCS1PrivateKey instead for this key format)` |
| rsa-3072-pkcs1.der | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse private key: key must be PKCS#8 DER: x509: failed to parse private key (use ParsePKCS1PrivateKey instead for this key format)` |
| rsa-3072-pkcs1.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key PEM must use the PRIVATE KEY label; convert the key to unencrypted PKCS#8` |
| rsa-3072-pkcs1.pem | js | `sign-data failed: Unsupported Key: The key must be an unencrypted PKCS#8 private key!` |
| rsa-3072-pkcs8-encrypted.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key PEM must use the PRIVATE KEY label; convert the key to unencrypted PKCS#8` |
| rsa-3072-pkcs8-encrypted.pem | js | `sign-data failed: Unsupported Key: The key must be an unencrypted PKCS#8 private key!` |
| rsa-3072-pkcs8-trailing-bytes.der | go | `sign-data failed: could not sign data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while signing data: could not parse private key: key must be PKCS#8 DER without trailing data` |
| rsa-3072-pkcs8-trailing-bytes.der | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse private key: key must be PKCS#8 DER without trailing data` |
| rsa-3072-pkcs8-two-blocks.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key must be a single PKCS#8 PEM block` |
| rsa-3072-pkcs8-two-blocks.pem | js | `sign-data failed: 3 INVALID_ARGUMENT: something went wrong while signing data: could not parse private key: key must be PKCS#8 DER without trailing data` |
| rsa-3072-pkcs8-wrong-label.pem | go | `sign-data failed: could not sign data through Crypto Broker: private key PEM must use the PRIVATE KEY label; convert the key to unencrypted PKCS#8` |
| rsa-3072-pkcs8-wrong-label.pem | js | `sign-data failed: Unsupported Key: The key must be an unencrypted PKCS#8 private key!` |
| rsa-3072-spki-trailing-bytes.der | go | `verify-data failed: could not verify data through Crypto Broker: rpc error: code = InvalidArgument desc = something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: x509: trailing data after ASN.1 of public-key` |
| rsa-3072-spki-trailing-bytes.der | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: x509: trailing data after ASN.1 of public-key` |
| rsa-3072-spki-two-blocks.pem | go | `verify-data failed: could not verify data through Crypto Broker: public key must be a single SubjectPublicKeyInfo PEM block` |
| rsa-3072-spki-two-blocks.pem | js | `verify-data failed: 3 INVALID_ARGUMENT: something went wrong while verifying data: could not parse public key: key must be SubjectPublicKeyInfo DER: asn1: structure error: tags don't match (16 vs {class:0 tag:13 length:45 isCompound:true}) {optional:false explicit:false application:false private:...` |
| rsa-3072-spki-wrong-label.pem | go | `verify-data failed: could not verify data through Crypto Broker: public key PEM must use the PUBLIC KEY label` |
| rsa-3072-spki-wrong-label.pem | js | `verify-data failed: Unsupported Key: The key must be a SubjectPublicKeyInfo (SPKI) public key!` |
