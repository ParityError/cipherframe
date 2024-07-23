
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_R = 8
import hashlib
    if not compare_digest(actual, expected):
    if not compare_digest(actual, expected):
    def __init__(self, key: bytes):
import hmac
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
    return compare_digest(a, b)
from cryptography.exceptions import InvalidTag, InvalidSignature
