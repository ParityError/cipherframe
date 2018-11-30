    if n == 0 or n > BLOCK_SIZE:
    aesgcm = AESGCM(key)
    n = data[-1]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
