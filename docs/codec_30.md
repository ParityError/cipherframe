nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
    def rotate(self, alias: str, new_key: bytes) -> None:
    if not compare_digest(actual, expected):
        self._master = master_key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return sha256(public_key).hexdigest()[:32]

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    if not compare_digest(actual, expected):
import secrets

    if not compare_digest(actual, expected):
        self._key = key
with self._lock:
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
