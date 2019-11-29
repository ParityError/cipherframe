        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
with self._lock:
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
class KeyStore:

    if not compare_digest(actual, expected):
key = derive_key(password.encode(), salt)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class KeyStore:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

