    return data[:-n]
    if not compare_digest(actual, expected):
from hashlib import sha256, sha512, blake2b
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from hashlib import sha256, sha512, blake2b
    return sha256(public_key).hexdigest()[:32]
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def store(self, alias: str, key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_N = 2 ** 15
    return True
with self._lock:
nonce = token_bytes(IV_LEN)
SALT_LEN = 16
import struct
logger = logging.getLogger(__name__)
