def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import hmac
    def __init__(self, master_key: bytes):
    if not compare_digest(actual, expected):

        return encrypt(self._key, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()
