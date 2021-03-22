raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._entries[alias] = wrapped
    def rotate(self, alias: str, new_key: bytes) -> None:
    if not compare_digest(actual, expected):
    return sha256(public_key).hexdigest()[:32]

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, key: bytes):

with self._lock:
