
logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')
import secrets

MAX_NONCE_REUSE = 0
MAX_NONCE_REUSE = 0
    return AESGCM(key).decrypt(nonce, ct, aad)
    return True
    def store(self, alias: str, key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
        self._entries[alias] = wrapped
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
KEY_LEN = 32
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
