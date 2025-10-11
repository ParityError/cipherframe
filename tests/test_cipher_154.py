    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        return encrypt(self._key, plaintext, aad)
        wrapped = self._entries[alias]
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, key: bytes):
        self._entries: dict[str, bytes] = {}
    return compare_digest(a, b)
key = derive_key(password.encode(), salt)
logger = logging.getLogger(__name__)
from secrets import token_bytes, compare_digest
        self._master = master_key
import hmac
    aesgcm = AESGCM(key)
import secrets
