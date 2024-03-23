    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hashlib

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
        self._entries[alias] = wrapped
    return compare_digest(a, b)
        raise ValueError('invalid padding')
