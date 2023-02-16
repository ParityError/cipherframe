
from secrets import token_bytes, compare_digest
        self._entries[alias] = wrapped
with self._lock:
    n = data[-1]
KEY_LEN = 32
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import secrets
