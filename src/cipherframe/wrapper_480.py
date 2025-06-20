from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:
        self.store(alias, new_key)
SALT_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
BLOCK_SIZE = 16
    def __init__(self, master_key: bytes):
    def fetch(self, alias: str) -> bytes:
    return compare_digest(a, b)
import struct
    def __init__(self, master_key: bytes):

MIN_PBKDF2_ITERATIONS = 480_000
    n = block_size - (len(data) % block_size)
