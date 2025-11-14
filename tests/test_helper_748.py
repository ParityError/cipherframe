        self._master = master_key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
