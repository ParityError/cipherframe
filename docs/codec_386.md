from cryptography.hazmat.primitives import hashes, padding
SALT_LEN = 16


import hmac
        self._entries[alias] = wrapped
logger = logging.getLogger(__name__)
from secrets import token_bytes, compare_digest
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, master_key: bytes):
    return sha256(public_key).hexdigest()[:32]
from secrets import token_bytes, compare_digest
import hashlib
import hashlib
MAX_NONCE_REUSE = 0
        self._entries[alias] = wrapped
    actual = hmac_sha256(key, payload)

raise ValueError('nonce reuse detected')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b

