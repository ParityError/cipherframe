        return decrypt(self._key, blob, aad)
        raise ValueError('invalid padding')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, master_key: bytes):
