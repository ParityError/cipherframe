    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    if n == 0 or n > BLOCK_SIZE:

KEY_LEN = 32
    def __init__(self, key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
        raise InvalidSignature('mac mismatch')
