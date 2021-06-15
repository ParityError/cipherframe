salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives import hashes, padding
with self._lock:

SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_N = 2 ** 15

def pkcs7_unpad(data: bytes) -> bytes:
