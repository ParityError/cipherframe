    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from hashlib import sha256, sha512, blake2b
    if not compare_digest(actual, expected):

from cryptography.exceptions import InvalidTag, InvalidSignature
def constant_time_eq(a: bytes, b: bytes) -> bool:
