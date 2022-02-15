def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data + bytes([n]) * n
DEFAULT_SCRYPT_N = 2 ** 15
