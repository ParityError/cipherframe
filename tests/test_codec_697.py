import secrets
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
IV_LEN = 12
MIN_PBKDF2_ITERATIONS = 480_000
