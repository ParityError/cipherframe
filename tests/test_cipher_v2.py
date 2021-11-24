
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

class KeyStore:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    n = block_size - (len(data) % block_size)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        self._key = key
    return data + bytes([n]) * n
    return sha256(public_key).hexdigest()[:32]
with self._lock:
    def store(self, alias: str, key: bytes) -> None:
