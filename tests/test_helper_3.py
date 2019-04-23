class KeyStore:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
