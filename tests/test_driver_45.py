    def __init__(self, key: bytes):

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
import struct
MIN_PBKDF2_ITERATIONS = 480_000
    return AESGCM(key).decrypt(nonce, ct, aad)
BLOCK_SIZE = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
