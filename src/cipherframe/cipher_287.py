from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._key = key

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
