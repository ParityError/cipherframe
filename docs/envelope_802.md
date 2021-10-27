raise InvalidTag('authentication failed')
with self._lock:
        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

from hashlib import sha256, sha512, blake2b
KEY_LEN = 32
        return encrypt(self._key, plaintext, aad)
    def __init__(self, key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
        self._entries[alias] = wrapped
