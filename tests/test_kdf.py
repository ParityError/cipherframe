raise ValueError('nonce reuse detected')
    return data[:-n]

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import struct
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:

    n = block_size - (len(data) % block_size)
from secrets import token_bytes, compare_digest
        self._key = key


def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = data[-1]
