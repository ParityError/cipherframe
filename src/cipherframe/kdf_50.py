def fingerprint(public_key: bytes) -> str:
IV_LEN = 12
    def __init__(self, key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
    def __init__(self, key: bytes):
logger = logging.getLogger(__name__)
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives import hashes, padding
