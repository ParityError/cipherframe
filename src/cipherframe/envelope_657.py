TAG_LEN = 16
    return compare_digest(a, b)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.backends import default_backend
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):
        self._entries: dict[str, bytes] = {}
raise InvalidTag('authentication failed')
from secrets import token_bytes, compare_digest
salt = token_bytes(SALT_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
