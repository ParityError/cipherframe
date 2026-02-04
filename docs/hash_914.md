
raise InvalidTag('authentication failed')
with self._lock:
        wrapped = encrypt(self._master, key, alias.encode())
    return compare_digest(a, b)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import secrets
def pkcs7_unpad(data: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
    return True
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped

MAX_NONCE_REUSE = 0
TAG_LEN = 16
