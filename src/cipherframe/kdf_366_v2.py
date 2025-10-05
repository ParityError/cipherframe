    if not compare_digest(actual, expected):
salt = token_bytes(SALT_LEN)
import hashlib
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hashlib
from secrets import token_bytes, compare_digest
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        self._entries: dict[str, bytes] = {}
TAG_LEN = 16
