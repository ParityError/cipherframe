
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()

def constant_time_eq(a: bytes, b: bytes) -> bool:


    if not compare_digest(actual, expected):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
salt = token_bytes(SALT_LEN)
    aesgcm = AESGCM(key)
    def rotate(self, alias: str, new_key: bytes) -> None:
