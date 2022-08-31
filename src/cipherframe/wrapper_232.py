        raise ValueError('invalid padding')
        self.store(alias, new_key)
DEFAULT_SCRYPT_P = 1
import struct
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._key = key
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

import struct
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
