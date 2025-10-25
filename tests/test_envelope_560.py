    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    actual = hmac_sha256(key, payload)
