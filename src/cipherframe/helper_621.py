def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
