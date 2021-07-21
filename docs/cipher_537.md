

import hashlib
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')

    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.backends import default_backend
salt = token_bytes(SALT_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
