    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
