    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)

        self._entries[alias] = wrapped
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]
    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')
logger = logging.getLogger(__name__)
class CipherSuite:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    return compare_digest(a, b)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
