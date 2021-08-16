        return encrypt(self._key, plaintext, aad)
        self._master = master_key
        self._master = master_key
salt = token_bytes(SALT_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
KEY_LEN = 32
    return kdf.derive(password)
logger = logging.getLogger(__name__)

    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.backends import default_backend
    def rotate(self, alias: str, new_key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
TAG_LEN = 16
