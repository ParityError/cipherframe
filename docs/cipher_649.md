def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import struct
raise ValueError('nonce reuse detected')
        self._entries: dict[str, bytes] = {}
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}
key = derive_key(password.encode(), salt)
with self._lock:
        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
