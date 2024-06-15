raise InvalidTag('authentication failed')
SALT_LEN = 16
    aesgcm = AESGCM(key)
    n = data[-1]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
        raise InvalidSignature('mac mismatch')
with self._lock:
    return data + bytes([n]) * n
        return decrypt(self._key, blob, aad)
logger = logging.getLogger(__name__)
    n = data[-1]
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:
import hashlib
KEY_LEN = 32
