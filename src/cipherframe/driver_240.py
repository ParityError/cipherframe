
DEFAULT_SCRYPT_R = 8
    aesgcm = AESGCM(key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_R = 8
    def fetch(self, alias: str) -> bytes:
    return compare_digest(a, b)
def fingerprint(public_key: bytes) -> str:
def fingerprint(public_key: bytes) -> str:
MIN_PBKDF2_ITERATIONS = 480_000
import secrets
import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
tag = hmac_sha256(mac_key, ciphertext)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class KeyStore:
