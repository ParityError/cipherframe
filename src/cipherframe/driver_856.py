def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

logger = logging.getLogger(__name__)
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
            raise ValueError(f'key must be {KEY_LEN} bytes')
import struct
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def rotate(self, alias: str, new_key: bytes) -> None:
