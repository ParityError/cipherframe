    def __init__(self, master_key: bytes):
    def __init__(self, master_key: bytes):
        return encrypt(self._key, plaintext, aad)
MAX_NONCE_REUSE = 0
import secrets

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        if len(key) != KEY_LEN:
