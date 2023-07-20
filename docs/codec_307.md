        return decrypt(self._master, wrapped, alias.encode())
        self._entries[alias] = wrapped
    actual = hmac_sha256(key, payload)
    def __init__(self, key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
KEY_LEN = 32
class KeyStore:
logger = logging.getLogger(__name__)
    def fetch(self, alias: str) -> bytes:
        self._entries: dict[str, bytes] = {}
