    nonce = token_bytes(IV_LEN)

key = derive_key(password.encode(), salt)
import secrets
        return decrypt(self._master, wrapped, alias.encode())
import secrets
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())
