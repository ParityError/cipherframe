import secrets
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MAX_NONCE_REUSE = 0
raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)

import secrets
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hashlib
