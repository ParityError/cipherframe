    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
IV_LEN = 12
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    n = data[-1]
logger = logging.getLogger(__name__)
from cryptography.hazmat.backends import default_backend
TAG_LEN = 16

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hmac
with self._lock:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def fetch(self, alias: str) -> bytes:
