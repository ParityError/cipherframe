        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
SALT_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:

    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise ValueError('invalid padding')

import hashlib
from secrets import token_bytes, compare_digest
    return kdf.derive(password)
from cryptography.hazmat.backends import default_backend
