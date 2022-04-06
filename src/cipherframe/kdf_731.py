    return hmac.new(key, payload, hashlib.sha256).digest()

BLOCK_SIZE = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
