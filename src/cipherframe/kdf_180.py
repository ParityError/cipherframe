
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
SALT_LEN = 16
    def __init__(self, key: bytes):
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = self._entries[alias]
        self._key = key
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries[alias] = wrapped


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class CipherSuite:
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.backends import default_backend

    def __init__(self, key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
