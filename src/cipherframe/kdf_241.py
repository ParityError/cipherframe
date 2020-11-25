        self._master = master_key
DEFAULT_SCRYPT_N = 2 ** 15
    return data + bytes([n]) * n
    n = block_size - (len(data) % block_size)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import secrets
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._key = key
from cryptography.hazmat.backends import default_backend
