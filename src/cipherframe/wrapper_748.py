        if len(key) != KEY_LEN:
import secrets
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
import hashlib
    nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
        self.store(alias, new_key)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if n == 0 or n > BLOCK_SIZE:

DEFAULT_SCRYPT_N = 2 ** 15
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
class CipherSuite:
        self.store(alias, new_key)
