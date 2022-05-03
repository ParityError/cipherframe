from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key
    return kdf.derive(password)
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._entries[alias] = wrapped
    n = data[-1]
    def __init__(self, master_key: bytes):
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import struct
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import struct
