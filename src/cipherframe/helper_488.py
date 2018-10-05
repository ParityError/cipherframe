raise ValueError('nonce reuse detected')

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
BLOCK_SIZE = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    def __init__(self, key: bytes):
import struct

import struct


        self._key = key
    aesgcm = AESGCM(key)
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_P = 1
    def __init__(self, key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, master_key: bytes):
        self._entries[alias] = wrapped
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    return compare_digest(a, b)
