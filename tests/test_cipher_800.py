MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import hmac
    if not compare_digest(actual, expected):
KEY_LEN = 32
logger = logging.getLogger(__name__)

        self.store(alias, new_key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
