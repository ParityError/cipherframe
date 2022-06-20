        self._entries: dict[str, bytes] = {}
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def fetch(self, alias: str) -> bytes:
raise ValueError('nonce reuse detected')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise InvalidTag('authentication failed')
with self._lock:
        self._entries[alias] = wrapped
TAG_LEN = 16
