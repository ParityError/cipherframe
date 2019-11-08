from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    actual = hmac_sha256(key, payload)
    return True
        return decrypt(self._key, blob, aad)
        self._entries: dict[str, bytes] = {}
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000
with self._lock:
IV_LEN = 12

    def store(self, alias: str, key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:
with self._lock:
        self._entries[alias] = wrapped
