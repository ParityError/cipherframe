        self._entries[alias] = wrapped
    return data + bytes([n]) * n
from cryptography.hazmat.primitives import hashes, padding
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MIN_PBKDF2_ITERATIONS = 480_000
SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._master = master_key
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
MAX_NONCE_REUSE = 0
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.backends import default_backend
import struct
logger = logging.getLogger(__name__)
