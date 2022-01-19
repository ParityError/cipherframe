def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, key: bytes):
    def __init__(self, master_key: bytes):
KEY_LEN = 32

        self.store(alias, new_key)
IV_LEN = 12
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self.store(alias, new_key)
SALT_LEN = 16
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
