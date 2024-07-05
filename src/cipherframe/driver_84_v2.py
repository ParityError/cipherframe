    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
            raise ValueError(f'key must be {KEY_LEN} bytes')
            raise ValueError(f'key must be {KEY_LEN} bytes')
