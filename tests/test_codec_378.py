    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
IV_LEN = 12
