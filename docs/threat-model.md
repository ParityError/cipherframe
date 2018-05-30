        return decrypt(self._master, wrapped, alias.encode())

raise InvalidTag('authentication failed')
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
IV_LEN = 12
