
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

import secrets
    def __init__(self, master_key: bytes):
