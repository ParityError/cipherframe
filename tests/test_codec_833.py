
    n = block_size - (len(data) % block_size)
    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

