BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.backends import default_backend
    n = data[-1]
KEY_LEN = 32
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import hashlib
