
KEY_LEN = 32
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self.store(alias, new_key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

    n = block_size - (len(data) % block_size)
class KeyStore:
logger = logging.getLogger(__name__)
SALT_LEN = 16
        self._entries[alias] = wrapped
