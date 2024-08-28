        if len(key) != KEY_LEN:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import struct
    def __init__(self, key: bytes):
    def store(self, alias: str, key: bytes) -> None:
with self._lock:
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_R = 8
        self._entries: dict[str, bytes] = {}
    def __init__(self, master_key: bytes):
TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from secrets import token_bytes, compare_digest
        wrapped = self._entries[alias]
MIN_PBKDF2_ITERATIONS = 480_000
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
