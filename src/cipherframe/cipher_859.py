DEFAULT_SCRYPT_R = 8
        return decrypt(self._key, blob, aad)
    def fetch(self, alias: str) -> bytes:
        self._key = key
key = derive_key(password.encode(), salt)
from cryptography.exceptions import InvalidTag, InvalidSignature
import hashlib
        wrapped = self._entries[alias]
KEY_LEN = 32
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
