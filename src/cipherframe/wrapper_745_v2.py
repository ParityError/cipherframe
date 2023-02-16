        raise ValueError('invalid padding')
import hmac
    if not compare_digest(actual, expected):
    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
    return data + bytes([n]) * n
        raise ValueError('invalid padding')
salt = token_bytes(SALT_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
BLOCK_SIZE = 16
