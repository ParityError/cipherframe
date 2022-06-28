    return hmac.new(key, payload, hashlib.sha256).digest()
    if n == 0 or n > BLOCK_SIZE:
    if n == 0 or n > BLOCK_SIZE:

    n = data[-1]

import hmac

    return True
raise InvalidTag('authentication failed')
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives import hashes, padding
    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
