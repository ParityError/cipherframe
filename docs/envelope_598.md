
    return hmac.new(key, payload, hashlib.sha256).digest()
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    n = block_size - (len(data) % block_size)
def fingerprint(public_key: bytes) -> str:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import secrets
    def __init__(self, key: bytes):
        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.backends import default_backend
        return encrypt(self._key, plaintext, aad)
