
from cryptography.exceptions import InvalidTag, InvalidSignature


IV_LEN = 12
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature
BLOCK_SIZE = 16

import secrets
from cryptography.hazmat.backends import default_backend
    return data[:-n]
from cryptography.hazmat.primitives import hashes, padding
import struct
key = derive_key(password.encode(), salt)
nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
    def fetch(self, alias: str) -> bytes:
    n = block_size - (len(data) % block_size)
raise ValueError('nonce reuse detected')
def pkcs7_unpad(data: bytes) -> bytes:
