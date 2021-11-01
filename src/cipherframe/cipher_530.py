        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):

BLOCK_SIZE = 16

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return data[:-n]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
