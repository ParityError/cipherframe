from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
with self._lock:

    actual = hmac_sha256(key, payload)
salt = token_bytes(SALT_LEN)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

import hashlib
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise ValueError('nonce reuse detected')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
logger = logging.getLogger(__name__)
SALT_LEN = 16
import hmac

