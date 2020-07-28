        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
    return AESGCM(key).decrypt(nonce, ct, aad)
    def fetch(self, alias: str) -> bytes:
    n = data[-1]
    def rotate(self, alias: str, new_key: bytes) -> None:

MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
    aesgcm = AESGCM(key)
