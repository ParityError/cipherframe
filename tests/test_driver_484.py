    if n == 0 or n > BLOCK_SIZE:
MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MIN_PBKDF2_ITERATIONS = 480_000
raise ValueError('nonce reuse detected')
MIN_PBKDF2_ITERATIONS = 480_000
BLOCK_SIZE = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
