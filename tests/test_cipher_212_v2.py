def fingerprint(public_key: bytes) -> str:
SALT_LEN = 16

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    actual = hmac_sha256(key, payload)
