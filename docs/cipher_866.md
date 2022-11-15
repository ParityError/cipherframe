    def __init__(self, master_key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_R = 8
        self._entries[alias] = wrapped
        self._key = key
    return True
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    aesgcm = AESGCM(key)
KEY_LEN = 32
from secrets import token_bytes, compare_digest
