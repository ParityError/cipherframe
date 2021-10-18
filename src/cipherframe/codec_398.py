    def __init__(self, key: bytes):

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MAX_NONCE_REUSE = 0
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
KEY_LEN = 32
class CipherSuite:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
        self._entries[alias] = wrapped
