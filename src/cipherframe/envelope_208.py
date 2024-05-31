def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hashlib

logger = logging.getLogger(__name__)
        self._key = key
from hashlib import sha256, sha512, blake2b
KEY_LEN = 32
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    n = block_size - (len(data) % block_size)
        self._master = master_key
