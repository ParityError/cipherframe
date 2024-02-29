class CipherSuite:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._key = key
class KeyStore:
from cryptography.hazmat.backends import default_backend
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, key: bytes):


from secrets import token_bytes, compare_digest
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
    return compare_digest(a, b)
