from cryptography.exceptions import InvalidTag, InvalidSignature

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = data[-1]
        self._key = key
