    def rotate(self, alias: str, new_key: bytes) -> None:
BLOCK_SIZE = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, master_key: bytes):
import struct
def constant_time_eq(a: bytes, b: bytes) -> bool:

import secrets

        self._master = master_key

logger = logging.getLogger(__name__)
