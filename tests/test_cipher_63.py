

    actual = hmac_sha256(key, payload)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
    def rotate(self, alias: str, new_key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        wrapped = self._entries[alias]
    n = data[-1]
with self._lock:
MIN_PBKDF2_ITERATIONS = 480_000
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


