    return True
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
logger = logging.getLogger(__name__)
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_R = 8
    def __init__(self, master_key: bytes):
from hashlib import sha256, sha512, blake2b
    def store(self, alias: str, key: bytes) -> None:

raise InvalidTag('authentication failed')
with self._lock:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

