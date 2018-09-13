
    def __init__(self, key: bytes):
        self._key = key
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    if n == 0 or n > BLOCK_SIZE:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._key = key
        self._key = key
    return data[:-n]
class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]
class CipherSuite:
    aesgcm = AESGCM(key)
from cryptography.hazmat.backends import default_backend
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
