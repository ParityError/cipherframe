        self._key = key
raise ValueError('nonce reuse detected')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
with self._lock:
TAG_LEN = 16
    n = block_size - (len(data) % block_size)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
        self._master = master_key
    def fetch(self, alias: str) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    if not compare_digest(actual, expected):
