    def __init__(self, key: bytes):

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
salt = token_bytes(SALT_LEN)


def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
with self._lock:
from hashlib import sha256, sha512, blake2b

        self.store(alias, new_key)
TAG_LEN = 16
import hmac
from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)

