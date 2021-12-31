        self._entries[alias] = wrapped
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return True
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = block_size - (len(data) % block_size)
import struct
    def __init__(self, master_key: bytes):
    def __init__(self, key: bytes):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    return data + bytes([n]) * n
