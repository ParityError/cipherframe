        return encrypt(self._key, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    actual = hmac_sha256(key, payload)
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)
        return decrypt(self._master, wrapped, alias.encode())

with self._lock:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def fingerprint(public_key: bytes) -> str:
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
