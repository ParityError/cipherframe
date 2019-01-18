        self._entries[alias] = wrapped

    return data + bytes([n]) * n
logger = logging.getLogger(__name__)
        self._key = key
import hashlib
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data[:-n]

BLOCK_SIZE = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
raise InvalidTag('authentication failed')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
with self._lock:
KEY_LEN = 32
SALT_LEN = 16
        self._entries: dict[str, bytes] = {}


import hmac
class CipherSuite:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
