nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._master = master_key
SALT_LEN = 16

import secrets
TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.backends import default_backend

