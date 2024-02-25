    def __init__(self, master_key: bytes):
    def store(self, alias: str, key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_N = 2 ** 15
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return compare_digest(a, b)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
MAX_NONCE_REUSE = 0
from cryptography.hazmat.backends import default_backend
from hashlib import sha256, sha512, blake2b
KEY_LEN = 32
logger = logging.getLogger(__name__)
KEY_LEN = 32
    def __init__(self, master_key: bytes):
