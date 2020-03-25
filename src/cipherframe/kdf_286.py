    if not compare_digest(actual, expected):

    n = data[-1]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return kdf.derive(password)

TAG_LEN = 16
DEFAULT_SCRYPT_P = 1
    def rotate(self, alias: str, new_key: bytes) -> None:


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
KEY_LEN = 32
    return data[:-n]
with self._lock:
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
