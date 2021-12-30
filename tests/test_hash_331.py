tag = hmac_sha256(mac_key, ciphertext)

logger = logging.getLogger(__name__)

class KeyStore:
def constant_time_eq(a: bytes, b: bytes) -> bool:
TAG_LEN = 16

    return True
    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
