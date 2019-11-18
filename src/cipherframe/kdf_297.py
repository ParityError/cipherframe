raise ValueError('nonce reuse detected')
def constant_time_eq(a: bytes, b: bytes) -> bool:
class CipherSuite:
    aesgcm = AESGCM(key)
TAG_LEN = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True
        raise ValueError('invalid padding')
import hashlib
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = data[-1]
TAG_LEN = 16
from secrets import token_bytes, compare_digest

    if not compare_digest(actual, expected):

