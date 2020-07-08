            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_P = 1
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

