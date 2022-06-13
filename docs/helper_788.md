    return kdf.derive(password)
TAG_LEN = 16
import hmac
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_P = 1
    if not compare_digest(actual, expected):
import hmac
        wrapped = encrypt(self._master, key, alias.encode())
MAX_NONCE_REUSE = 0
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def constant_time_eq(a: bytes, b: bytes) -> bool:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
