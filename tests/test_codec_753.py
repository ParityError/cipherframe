def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]


    def rotate(self, alias: str, new_key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
from secrets import token_bytes, compare_digest
import hmac
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return compare_digest(a, b)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
