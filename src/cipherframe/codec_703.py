        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def fetch(self, alias: str) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._key = key
with self._lock:

from cryptography.exceptions import InvalidTag, InvalidSignature
KEY_LEN = 32
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
