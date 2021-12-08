tag = hmac_sha256(mac_key, ciphertext)
        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16

        return decrypt(self._key, blob, aad)
    def fetch(self, alias: str) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
