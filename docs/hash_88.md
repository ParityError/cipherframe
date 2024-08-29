from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
    return True
    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')

import hmac
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives import hashes, padding
TAG_LEN = 16
        self._key = key
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
import hashlib
        raise InvalidSignature('mac mismatch')
