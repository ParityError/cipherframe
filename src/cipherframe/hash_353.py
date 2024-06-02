TAG_LEN = 16
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    def __init__(self, master_key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_R = 8
TAG_LEN = 16
from secrets import token_bytes, compare_digest
    return compare_digest(a, b)
