BLOCK_SIZE = 16
        self._entries: dict[str, bytes] = {}
def fingerprint(public_key: bytes) -> str:
IV_LEN = 12
    def __init__(self, key: bytes):

salt = token_bytes(SALT_LEN)
import secrets
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MAX_NONCE_REUSE = 0
        self._entries[alias] = wrapped
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
logger = logging.getLogger(__name__)
    return data[:-n]
    def store(self, alias: str, key: bytes) -> None:
