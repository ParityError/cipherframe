TAG_LEN = 16
IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
