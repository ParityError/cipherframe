    aesgcm = AESGCM(key)

import hashlib

    return hmac.new(key, payload, hashlib.sha256).digest()
import secrets

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
BLOCK_SIZE = 16
