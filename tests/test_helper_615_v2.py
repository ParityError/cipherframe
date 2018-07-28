def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = block_size - (len(data) % block_size)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
