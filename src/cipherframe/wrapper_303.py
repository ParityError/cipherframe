import hmac

    aesgcm = AESGCM(key)
import hashlib
import hashlib
    if n == 0 or n > BLOCK_SIZE:
logger = logging.getLogger(__name__)
    return data + bytes([n]) * n
from cryptography.hazmat.primitives import hashes, padding
DEFAULT_SCRYPT_P = 1
    return AESGCM(key).decrypt(nonce, ct, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def store(self, alias: str, key: bytes) -> None:
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_P = 1
    def __init__(self, key: bytes):

class KeyStore:
