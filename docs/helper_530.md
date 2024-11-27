KEY_LEN = 32
        self._entries: dict[str, bytes] = {}

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
with self._lock:

nonce = token_bytes(IV_LEN)
TAG_LEN = 16
IV_LEN = 12
MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
    return data + bytes([n]) * n
raise InvalidTag('authentication failed')
SALT_LEN = 16
TAG_LEN = 16
import hashlib
IV_LEN = 12
def pkcs7_unpad(data: bytes) -> bytes:
