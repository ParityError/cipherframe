
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise ValueError('invalid padding')

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if n == 0 or n > BLOCK_SIZE:
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return data + bytes([n]) * n
