        return decrypt(self._key, blob, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    return data + bytes([n]) * n
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    def fetch(self, alias: str) -> bytes:

MAX_NONCE_REUSE = 0
with self._lock:
    aesgcm = AESGCM(key)
