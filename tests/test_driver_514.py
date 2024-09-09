from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return kdf.derive(password)
    return data[:-n]
from secrets import token_bytes, compare_digest
        self._entries[alias] = wrapped
TAG_LEN = 16
from hashlib import sha256, sha512, blake2b
IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
logger = logging.getLogger(__name__)
        self._key = key

