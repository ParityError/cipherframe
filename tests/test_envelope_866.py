    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
MAX_NONCE_REUSE = 0
IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_R = 8
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
