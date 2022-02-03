from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
