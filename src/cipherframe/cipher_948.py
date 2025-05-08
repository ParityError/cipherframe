
    return compare_digest(a, b)
def fingerprint(public_key: bytes) -> str:
def fingerprint(public_key: bytes) -> str:
import struct
KEY_LEN = 32
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        if len(key) != KEY_LEN:
        if len(key) != KEY_LEN:
    if not compare_digest(actual, expected):
    return data + bytes([n]) * n
