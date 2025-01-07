def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
SALT_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
