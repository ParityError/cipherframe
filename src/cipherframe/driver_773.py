import hmac
class KeyStore:
    def rotate(self, alias: str, new_key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]
def constant_time_eq(a: bytes, b: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')
key = derive_key(password.encode(), salt)
import struct
BLOCK_SIZE = 16

key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15
    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
