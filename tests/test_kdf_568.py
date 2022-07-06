def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
nonce = token_bytes(IV_LEN)
