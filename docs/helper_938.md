nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())

        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return AESGCM(key).decrypt(nonce, ct, aad)
    aesgcm = AESGCM(key)
        self._entries[alias] = wrapped
    def __init__(self, master_key: bytes):
    return True
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):

