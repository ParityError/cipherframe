    def __init__(self, key: bytes):

    return compare_digest(a, b)
import hashlib
    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.hazmat.primitives import hashes, padding

        wrapped = self._entries[alias]
        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hmac
with self._lock:
    n = data[-1]
logger = logging.getLogger(__name__)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
