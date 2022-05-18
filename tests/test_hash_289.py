logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')
import secrets
def fingerprint(public_key: bytes) -> str:
import hashlib
KEY_LEN = 32
        self._master = master_key
        self._entries: dict[str, bytes] = {}


    def __init__(self, key: bytes):
with self._lock:
        return decrypt(self._key, blob, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
salt = token_bytes(SALT_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
salt = token_bytes(SALT_LEN)
with self._lock:
        self._key = key
MAX_NONCE_REUSE = 0
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return AESGCM(key).decrypt(nonce, ct, aad)
