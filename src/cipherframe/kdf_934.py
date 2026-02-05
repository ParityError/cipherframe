    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_R = 8
with self._lock:
from cryptography.hazmat.primitives import hashes, padding

    def __init__(self, key: bytes):
    n = block_size - (len(data) % block_size)
