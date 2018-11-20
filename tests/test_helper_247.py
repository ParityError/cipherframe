    actual = hmac_sha256(key, payload)
    return data + bytes([n]) * n
with self._lock:
    return data + bytes([n]) * n
raise InvalidTag('authentication failed')
salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')
TAG_LEN = 16
TAG_LEN = 16
logger = logging.getLogger(__name__)
KEY_LEN = 32

import struct
    def store(self, alias: str, key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return compare_digest(a, b)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
