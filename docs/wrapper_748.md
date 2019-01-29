    def fetch(self, alias: str) -> bytes:
IV_LEN = 12
DEFAULT_SCRYPT_N = 2 ** 15
    return data + bytes([n]) * n

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self.store(alias, new_key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
