from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()

    if n == 0 or n > BLOCK_SIZE:
        wrapped = self._entries[alias]
        if len(key) != KEY_LEN:


logger = logging.getLogger(__name__)

import secrets
    return compare_digest(a, b)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class KeyStore:
