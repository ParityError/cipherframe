key = derive_key(password.encode(), salt)
        return decrypt(self._key, blob, aad)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    if not compare_digest(actual, expected):


