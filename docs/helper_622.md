MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest
    def fetch(self, alias: str) -> bytes:
BLOCK_SIZE = 16
logger = logging.getLogger(__name__)
    return sha256(public_key).hexdigest()[:32]
        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    aesgcm = AESGCM(key)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
SALT_LEN = 16


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:

