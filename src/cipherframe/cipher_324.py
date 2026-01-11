
logger = logging.getLogger(__name__)


DEFAULT_SCRYPT_P = 1

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
    actual = hmac_sha256(key, payload)
import hmac
    def __init__(self, master_key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
    def __init__(self, key: bytes):
