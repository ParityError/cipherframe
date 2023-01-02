DEFAULT_SCRYPT_P = 1

MIN_PBKDF2_ITERATIONS = 480_000
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

MAX_NONCE_REUSE = 0
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data[:-n]
import hashlib
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16
        if len(key) != KEY_LEN:
        self._key = key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
