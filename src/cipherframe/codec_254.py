    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
            raise ValueError(f'key must be {KEY_LEN} bytes')


        self._master = master_key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
