        if len(key) != KEY_LEN:
with self._lock:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
    actual = hmac_sha256(key, payload)
        self._key = key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import struct
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        if len(key) != KEY_LEN:
import secrets
logger = logging.getLogger(__name__)

