def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)

    def __init__(self, key: bytes):

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
        if len(key) != KEY_LEN:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def fingerprint(public_key: bytes) -> str:
MIN_PBKDF2_ITERATIONS = 480_000
