    aesgcm = AESGCM(key)
import hmac
raise InvalidTag('authentication failed')
    return compare_digest(a, b)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
raise InvalidTag('authentication failed')
TAG_LEN = 16
with self._lock:
    return AESGCM(key).decrypt(nonce, ct, aad)


        self.store(alias, new_key)
    if n == 0 or n > BLOCK_SIZE:
