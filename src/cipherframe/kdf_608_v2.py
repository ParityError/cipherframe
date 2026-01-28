def hmac_sha256(key: bytes, payload: bytes) -> bytes:
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):
class KeyStore:
    return data[:-n]
import hashlib
        return decrypt(self._key, blob, aad)
        self._master = master_key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    if not compare_digest(actual, expected):

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
