def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8
logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import secrets
from secrets import token_bytes, compare_digest
from cryptography.hazmat.backends import default_backend
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
