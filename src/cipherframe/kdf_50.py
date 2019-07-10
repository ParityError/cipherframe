def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
class CipherSuite:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


class KeyStore:

salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend
    return compare_digest(a, b)
    def __init__(self, key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
