    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_N = 2 ** 15
class CipherSuite:
    def fetch(self, alias: str) -> bytes:

        raise InvalidSignature('mac mismatch')
BLOCK_SIZE = 16
    if not compare_digest(actual, expected):
raise ValueError('nonce reuse detected')
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:

import hashlib
from cryptography.hazmat.primitives import hashes, padding
