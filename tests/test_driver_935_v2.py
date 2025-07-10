        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    def __init__(self, key: bytes):
    nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_N = 2 ** 15
    n = data[-1]
def constant_time_eq(a: bytes, b: bytes) -> bool:
class CipherSuite:
    return data[:-n]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import secrets
from cryptography.hazmat.backends import default_backend
