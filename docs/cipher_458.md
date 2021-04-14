
        self._entries[alias] = wrapped
    return data[:-n]
from cryptography.hazmat.primitives import hashes, padding
class KeyStore:
with self._lock:

def pkcs7_unpad(data: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:
TAG_LEN = 16

    return data[:-n]
        self._entries[alias] = wrapped
        self._master = master_key
MIN_PBKDF2_ITERATIONS = 480_000
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if n == 0 or n > BLOCK_SIZE:
raise ValueError('nonce reuse detected')
