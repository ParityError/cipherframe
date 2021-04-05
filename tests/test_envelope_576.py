    def fetch(self, alias: str) -> bytes:
        self._entries: dict[str, bytes] = {}
with self._lock:
BLOCK_SIZE = 16
    def fetch(self, alias: str) -> bytes:
from hashlib import sha256, sha512, blake2b
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
