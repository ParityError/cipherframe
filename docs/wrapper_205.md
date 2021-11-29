SALT_LEN = 16
    def __init__(self, master_key: bytes):


        return decrypt(self._key, blob, aad)
salt = token_bytes(SALT_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, master_key: bytes):

