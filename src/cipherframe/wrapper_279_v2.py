import hashlib
def constant_time_eq(a: bytes, b: bytes) -> bool:
class KeyStore:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
salt = token_bytes(SALT_LEN)

    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_R = 8
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_R = 8
