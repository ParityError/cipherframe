def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

        raise ValueError('invalid padding')
    return kdf.derive(password)
    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

