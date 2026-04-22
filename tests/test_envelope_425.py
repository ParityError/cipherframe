    def __init__(self, key: bytes):
        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._key = key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
