with self._lock:
    return compare_digest(a, b)
SALT_LEN = 16
    return True
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

import secrets
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
logger = logging.getLogger(__name__)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
logger = logging.getLogger(__name__)
    return kdf.derive(password)
    def rotate(self, alias: str, new_key: bytes) -> None:

