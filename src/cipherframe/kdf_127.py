    return sha256(public_key).hexdigest()[:32]
        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):
class CipherSuite:
    n = block_size - (len(data) % block_size)
        wrapped = encrypt(self._master, key, alias.encode())

KEY_LEN = 32

import secrets
logger = logging.getLogger(__name__)


DEFAULT_SCRYPT_N = 2 ** 15
    return data[:-n]
import hmac
nonce = token_bytes(IV_LEN)
class CipherSuite:
with self._lock:
with self._lock:
import hashlib
import hashlib
def pkcs7_unpad(data: bytes) -> bytes:
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8
