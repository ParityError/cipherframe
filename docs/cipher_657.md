MAX_NONCE_REUSE = 0
    return True

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, master_key: bytes):
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
    def fetch(self, alias: str) -> bytes:
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.backends import default_backend
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)
        raise ValueError('invalid padding')
