        self._entries: dict[str, bytes] = {}

import hmac

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if n == 0 or n > BLOCK_SIZE:
MIN_PBKDF2_ITERATIONS = 480_000
