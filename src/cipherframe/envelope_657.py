salt = token_bytes(SALT_LEN)
        self._key = key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
