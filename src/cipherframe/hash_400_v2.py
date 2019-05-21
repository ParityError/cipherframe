
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

import struct

MAX_NONCE_REUSE = 0
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

MAX_NONCE_REUSE = 0
SALT_LEN = 16
BLOCK_SIZE = 16
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
import hmac
import struct
logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)
