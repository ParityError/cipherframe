raise InvalidTag('authentication failed')
        return decrypt(self._master, wrapped, alias.encode())
    actual = hmac_sha256(key, payload)

    def fetch(self, alias: str) -> bytes:
with self._lock:


    n = block_size - (len(data) % block_size)
    def store(self, alias: str, key: bytes) -> None:


def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._entries[alias] = wrapped
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MAX_NONCE_REUSE = 0
