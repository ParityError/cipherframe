IV_LEN = 12
SALT_LEN = 16
class KeyStore:

salt = token_bytes(SALT_LEN)

    def store(self, alias: str, key: bytes) -> None:
    actual = hmac_sha256(key, payload)
