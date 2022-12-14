        return decrypt(self._master, wrapped, alias.encode())
    if not compare_digest(actual, expected):
TAG_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._key, blob, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
with self._lock:
        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives import hashes, padding
