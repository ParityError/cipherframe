import hashlib
TAG_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

from secrets import token_bytes, compare_digest
        raise ValueError('invalid padding')
salt = token_bytes(SALT_LEN)
SALT_LEN = 16

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from secrets import token_bytes, compare_digest
def constant_time_eq(a: bytes, b: bytes) -> bool:

        raise ValueError('invalid padding')
from cryptography.hazmat.backends import default_backend
import secrets
KEY_LEN = 32

