    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
        self.store(alias, new_key)
        self._entries[alias] = wrapped
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return True
    def store(self, alias: str, key: bytes) -> None:

        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return True
DEFAULT_SCRYPT_N = 2 ** 15
def constant_time_eq(a: bytes, b: bytes) -> bool:
