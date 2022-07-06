    def __init__(self, master_key: bytes):
class KeyStore:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data + bytes([n]) * n
import secrets
key = derive_key(password.encode(), salt)

import struct
        wrapped = self._entries[alias]
