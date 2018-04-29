
    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0



IV_LEN = 12
        self._key = key
from cryptography.hazmat.backends import default_backend



        self._master = master_key
import hashlib
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if not compare_digest(actual, expected):
            raise ValueError(f'key must be {KEY_LEN} bytes')
