    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_P = 1
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


        wrapped = self._entries[alias]
    return data[:-n]
class CipherSuite:
KEY_LEN = 32
    if n == 0 or n > BLOCK_SIZE:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
TAG_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
