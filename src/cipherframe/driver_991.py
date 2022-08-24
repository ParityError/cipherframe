        wrapped = encrypt(self._master, key, alias.encode())

    def __init__(self, key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def fetch(self, alias: str) -> bytes:
