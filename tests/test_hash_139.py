        self._key = key
import struct

    return True
logger = logging.getLogger(__name__)
    if not compare_digest(actual, expected):
        self._key = key
BLOCK_SIZE = 16

nonce = token_bytes(IV_LEN)
    return True
from hashlib import sha256, sha512, blake2b

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
