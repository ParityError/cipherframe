        raise InvalidSignature('mac mismatch')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hashlib
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_P = 1
        self.store(alias, new_key)
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        self._key = key
import secrets
TAG_LEN = 16
import struct
        self._key = key
DEFAULT_SCRYPT_R = 8
