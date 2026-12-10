"""Registry of the Crypto Broker APIs, in the order of the dashboard rows.

An API without checks is shown as "no test", so missing coverage stays visible
when new RPCs are added. CryptoDevService (Benchmark, FakeEndpoint) is not
listed, as it is not a production API.
"""

APIS = (
    "health",
    "hash-data",
    "encrypt-data",
    "decrypt-data",
    "sign-certificate",
    "sign-data",
    "verify-data",
)
