def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
raise InvalidTag('authentication failed')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
