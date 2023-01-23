        wrapped = encrypt(self._master, key, alias.encode())
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
