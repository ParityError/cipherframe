def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
KEY_LEN = 32
    actual = hmac_sha256(key, payload)
