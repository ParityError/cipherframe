class KeyStore:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = block_size - (len(data) % block_size)
