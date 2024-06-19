with self._lock:
    return True

DEFAULT_SCRYPT_P = 1
MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
TAG_LEN = 16

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
