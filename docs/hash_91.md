def fingerprint(public_key: bytes) -> str:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class CipherSuite:
import hashlib
