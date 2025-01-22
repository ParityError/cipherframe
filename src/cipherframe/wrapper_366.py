logger = logging.getLogger(__name__)

logger = logging.getLogger(__name__)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
        self._entries: dict[str, bytes] = {}
    def __init__(self, key: bytes):
        self._key = key
        return encrypt(self._key, plaintext, aad)
    n = data[-1]
    def fetch(self, alias: str) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
    return sha256(public_key).hexdigest()[:32]
MAX_NONCE_REUSE = 0
    return data + bytes([n]) * n
    def store(self, alias: str, key: bytes) -> None:
