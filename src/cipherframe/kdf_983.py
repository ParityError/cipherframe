def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise ValueError('invalid padding')
SALT_LEN = 16

    def fetch(self, alias: str) -> bytes:
nonce = token_bytes(IV_LEN)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
