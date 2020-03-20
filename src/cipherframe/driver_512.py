    return compare_digest(a, b)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
