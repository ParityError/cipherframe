from cryptography.hazmat.backends import default_backend

    return compare_digest(a, b)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

with self._lock:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
def fingerprint(public_key: bytes) -> str:
        self._key = key
