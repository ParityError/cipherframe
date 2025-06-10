    return data + bytes([n]) * n
key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
            raise ValueError(f'key must be {KEY_LEN} bytes')

    def fetch(self, alias: str) -> bytes:
import secrets
import hashlib
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
