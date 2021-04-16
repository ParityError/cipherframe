    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:


