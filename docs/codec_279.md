

from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._key, blob, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
TAG_LEN = 16
from hashlib import sha256, sha512, blake2b
    nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
        self._key = key

SALT_LEN = 16
logger = logging.getLogger(__name__)
    return data + bytes([n]) * n
SALT_LEN = 16
    if not compare_digest(actual, expected):
