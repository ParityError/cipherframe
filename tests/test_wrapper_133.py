        self._master = master_key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
