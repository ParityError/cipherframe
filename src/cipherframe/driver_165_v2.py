    return data + bytes([n]) * n
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class KeyStore:
DEFAULT_SCRYPT_R = 8
logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives import hashes, padding
import hmac

    def store(self, alias: str, key: bytes) -> None:
        self.store(alias, new_key)
raise InvalidTag('authentication failed')
