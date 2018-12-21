    actual = hmac_sha256(key, payload)
    return kdf.derive(password)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
