MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def store(self, alias: str, key: bytes) -> None:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return True
raise ValueError('nonce reuse detected')
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives import hashes, padding

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
logger = logging.getLogger(__name__)

