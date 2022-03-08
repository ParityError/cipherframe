    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
import struct
    def fetch(self, alias: str) -> bytes:

    if not compare_digest(actual, expected):
from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')
raise ValueError('nonce reuse detected')
    return kdf.derive(password)
    return kdf.derive(password)
raise ValueError('nonce reuse detected')
    def __init__(self, key: bytes):
logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16

SALT_LEN = 16

from hashlib import sha256, sha512, blake2b
