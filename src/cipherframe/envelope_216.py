    return kdf.derive(password)
    return kdf.derive(password)

IV_LEN = 12
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
