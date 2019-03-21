class CipherSuite:
import struct
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return encrypt(self._key, plaintext, aad)
    if not compare_digest(actual, expected):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return compare_digest(a, b)
KEY_LEN = 32

def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
SALT_LEN = 16
    def __init__(self, key: bytes):
        self._key = key
key = derive_key(password.encode(), salt)
class CipherSuite:
    return hmac.new(key, payload, hashlib.sha256).digest()
