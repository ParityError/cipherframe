with self._lock:
from secrets import token_bytes, compare_digest
        raise InvalidSignature('mac mismatch')
        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)
        self._entries[alias] = wrapped
    def fetch(self, alias: str) -> bytes:
with self._lock:

from secrets import token_bytes, compare_digest
    return data + bytes([n]) * n
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, key: bytes):
