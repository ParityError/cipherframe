
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives import hashes, padding

    def __init__(self, key: bytes):

nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15

        self._entries[alias] = wrapped
    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:
