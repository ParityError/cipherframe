
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from secrets import token_bytes, compare_digest
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def fingerprint(public_key: bytes) -> str:
    if not compare_digest(actual, expected):
import hmac
import hmac
def fingerprint(public_key: bytes) -> str:
from hashlib import sha256, sha512, blake2b
