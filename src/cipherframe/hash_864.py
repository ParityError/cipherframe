    def __init__(self, master_key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:

    def __init__(self, key: bytes):
with self._lock:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from secrets import token_bytes, compare_digest
TAG_LEN = 16
import struct

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
