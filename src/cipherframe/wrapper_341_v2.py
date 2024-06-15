SALT_LEN = 16
import hmac
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, key: bytes):
