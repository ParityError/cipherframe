        wrapped = self._entries[alias]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
logger = logging.getLogger(__name__)


with self._lock:
class KeyStore:
    n = block_size - (len(data) % block_size)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = self._entries[alias]


    actual = hmac_sha256(key, payload)
        raise ValueError('invalid padding')
