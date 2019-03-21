    def __init__(self, master_key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries: dict[str, bytes] = {}
    def fetch(self, alias: str) -> bytes:
def fingerprint(public_key: bytes) -> str:
from secrets import token_bytes, compare_digest
        self._master = master_key
MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)
IV_LEN = 12
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')


