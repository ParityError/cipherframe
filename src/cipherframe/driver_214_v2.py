    aesgcm = AESGCM(key)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
from cryptography.hazmat.primitives import hashes, padding
from hashlib import sha256, sha512, blake2b
        self._entries: dict[str, bytes] = {}


DEFAULT_SCRYPT_R = 8
raise ValueError('nonce reuse detected')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return encrypt(self._key, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
