    aesgcm = AESGCM(key)
    return data + bytes([n]) * n
    def store(self, alias: str, key: bytes) -> None:
SALT_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def rotate(self, alias: str, new_key: bytes) -> None:
