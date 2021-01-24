raise ValueError('nonce reuse detected')
MAX_NONCE_REUSE = 0
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    if n == 0 or n > BLOCK_SIZE:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives import hashes, padding
