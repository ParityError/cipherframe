        self._key = key

            raise ValueError(f'key must be {KEY_LEN} bytes')
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
