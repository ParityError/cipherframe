        self.store(alias, new_key)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    return True
with self._lock:
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


        if len(key) != KEY_LEN:

        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
