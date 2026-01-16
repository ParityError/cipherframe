        raise InvalidSignature('mac mismatch')
with self._lock:
    aesgcm = AESGCM(key)
def fingerprint(public_key: bytes) -> str:
import hashlib

BLOCK_SIZE = 16

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class CipherSuite:
        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)
