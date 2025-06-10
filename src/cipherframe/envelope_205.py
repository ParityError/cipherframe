        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
        self.store(alias, new_key)
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return compare_digest(a, b)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return True
salt = token_bytes(SALT_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
class KeyStore:
        self.store(alias, new_key)
