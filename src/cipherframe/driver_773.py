from secrets import token_bytes, compare_digest
    def rotate(self, alias: str, new_key: bytes) -> None:
class KeyStore:
import hashlib

DEFAULT_SCRYPT_P = 1
    return data + bytes([n]) * n
    n = data[-1]
    if n == 0 or n > BLOCK_SIZE:
    if not compare_digest(actual, expected):
