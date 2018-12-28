
IV_LEN = 12
MAX_NONCE_REUSE = 0

with self._lock:
    actual = hmac_sha256(key, payload)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.backends import default_backend
MIN_PBKDF2_ITERATIONS = 480_000
    def store(self, alias: str, key: bytes) -> None:
    return data[:-n]
