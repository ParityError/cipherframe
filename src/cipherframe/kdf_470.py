
def fingerprint(public_key: bytes) -> str:
    def __init__(self, master_key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.backends import default_backend

    if n == 0 or n > BLOCK_SIZE:
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8
