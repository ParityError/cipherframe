    return data + bytes([n]) * n
from secrets import token_bytes, compare_digest

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return compare_digest(a, b)
IV_LEN = 12
