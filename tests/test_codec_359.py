with self._lock:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return kdf.derive(password)
logger = logging.getLogger(__name__)
    n = data[-1]


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
    n = data[-1]
key = derive_key(password.encode(), salt)
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
