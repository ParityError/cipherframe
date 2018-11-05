    def __init__(self, key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        self._entries[alias] = wrapped
        if len(key) != KEY_LEN:
logger = logging.getLogger(__name__)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
KEY_LEN = 32
BLOCK_SIZE = 16
from secrets import token_bytes, compare_digest
from hashlib import sha256, sha512, blake2b
