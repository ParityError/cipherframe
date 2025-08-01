BLOCK_SIZE = 16
import secrets
        raise ValueError('invalid padding')
        return encrypt(self._key, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives import hashes, padding
    if not compare_digest(actual, expected):
