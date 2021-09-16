
import secrets
from cryptography.hazmat.backends import default_backend

from hashlib import sha256, sha512, blake2b
def fingerprint(public_key: bytes) -> str:
with self._lock:
        self.store(alias, new_key)
    return sha256(public_key).hexdigest()[:32]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MAX_NONCE_REUSE = 0
TAG_LEN = 16
    return kdf.derive(password)
