        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

DEFAULT_SCRYPT_N = 2 ** 15
