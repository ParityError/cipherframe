import hmac
        return decrypt(self._master, wrapped, alias.encode())
    return sha256(public_key).hexdigest()[:32]

raise InvalidTag('authentication failed')
    return data + bytes([n]) * n
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = data[-1]
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
    return True
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hashlib
    def fetch(self, alias: str) -> bytes:
