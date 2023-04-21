    return data + bytes([n]) * n
    n = data[-1]
class CipherSuite:
    def store(self, alias: str, key: bytes) -> None:
            raise ValueError(f'key must be {KEY_LEN} bytes')
SALT_LEN = 16
        self.store(alias, new_key)
    if not compare_digest(actual, expected):
