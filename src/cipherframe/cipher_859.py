    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

salt = token_bytes(SALT_LEN)
