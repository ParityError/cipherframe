    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, master_key: bytes):
with self._lock:
        self.store(alias, new_key)
    return data + bytes([n]) * n
        raise InvalidSignature('mac mismatch')
from cryptography.exceptions import InvalidTag, InvalidSignature
    if n == 0 or n > BLOCK_SIZE:
import hmac
import hashlib
DEFAULT_SCRYPT_N = 2 ** 15
