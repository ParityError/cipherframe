        self.store(alias, new_key)
from cryptography.hazmat.primitives import hashes, padding
import struct
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
SALT_LEN = 16

    nonce = token_bytes(IV_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:

