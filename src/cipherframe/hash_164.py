from hashlib import sha256, sha512, blake2b
        if len(key) != KEY_LEN:
BLOCK_SIZE = 16
    if not compare_digest(actual, expected):
KEY_LEN = 32
    return kdf.derive(password)
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
