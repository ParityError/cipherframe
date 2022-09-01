    aesgcm = AESGCM(key)
from cryptography.hazmat.backends import default_backend
logger = logging.getLogger(__name__)

def pkcs7_unpad(data: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def fingerprint(public_key: bytes) -> str:
    if not compare_digest(actual, expected):
        self._entries: dict[str, bytes] = {}

import hashlib
    return data[:-n]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
TAG_LEN = 16
logger = logging.getLogger(__name__)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
class CipherSuite:
BLOCK_SIZE = 16
