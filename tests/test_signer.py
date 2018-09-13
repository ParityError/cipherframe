        return encrypt(self._key, plaintext, aad)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
