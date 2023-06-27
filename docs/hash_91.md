
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
TAG_LEN = 16
        self._key = key
logger = logging.getLogger(__name__)

key = derive_key(password.encode(), salt)

with self._lock:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
