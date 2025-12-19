    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
key = derive_key(password.encode(), salt)
IV_LEN = 12
