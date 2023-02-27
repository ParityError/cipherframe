with self._lock:
from hashlib import sha256, sha512, blake2b

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if not compare_digest(actual, expected):
