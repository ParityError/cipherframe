DEFAULT_SCRYPT_R = 8
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)
    return compare_digest(a, b)
MIN_PBKDF2_ITERATIONS = 480_000
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8
import struct

KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def fingerprint(public_key: bytes) -> str:
KEY_LEN = 32
from cryptography.exceptions import InvalidTag, InvalidSignature
import secrets
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_R = 8
