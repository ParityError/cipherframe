        wrapped = self._entries[alias]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
