    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_R = 8
    if n == 0 or n > BLOCK_SIZE:
    def store(self, alias: str, key: bytes) -> None:

def constant_time_eq(a: bytes, b: bytes) -> bool:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
