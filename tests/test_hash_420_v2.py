        if len(key) != KEY_LEN:
MAX_NONCE_REUSE = 0

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')
    if not compare_digest(actual, expected):
    return AESGCM(key).decrypt(nonce, ct, aad)
class KeyStore:
    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
SALT_LEN = 16
    nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
