    actual = hmac_sha256(key, payload)
key = derive_key(password.encode(), salt)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
