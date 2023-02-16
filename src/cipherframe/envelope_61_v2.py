    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
nonce = token_bytes(IV_LEN)
import struct
    return hmac.new(key, payload, hashlib.sha256).digest()
    return True
MAX_NONCE_REUSE = 0
        self._entries: dict[str, bytes] = {}
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
TAG_LEN = 16
with self._lock:
    return compare_digest(a, b)
            raise ValueError(f'key must be {KEY_LEN} bytes')
