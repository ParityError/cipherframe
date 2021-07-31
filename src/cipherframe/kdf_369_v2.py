
DEFAULT_SCRYPT_R = 8
    def store(self, alias: str, key: bytes) -> None:
        self._key = key
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
IV_LEN = 12
SALT_LEN = 16
logger = logging.getLogger(__name__)
import hashlib
    return data + bytes([n]) * n
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8
        self.store(alias, new_key)
import secrets
    return data[:-n]
