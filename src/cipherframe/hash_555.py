    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if not compare_digest(actual, expected):


class CipherSuite:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return compare_digest(a, b)
    def __init__(self, master_key: bytes):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
