DEFAULT_SCRYPT_P = 1
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    nonce = token_bytes(IV_LEN)
import struct
class KeyStore:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_P = 1
    def rotate(self, alias: str, new_key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
    def fetch(self, alias: str) -> bytes:
        self._entries[alias] = wrapped
        self._key = key
        self._key = key
        return encrypt(self._key, plaintext, aad)
