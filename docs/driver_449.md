raise InvalidTag('authentication failed')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
raise ValueError('nonce reuse detected')
    actual = hmac_sha256(key, payload)
class KeyStore:
        raise ValueError('invalid padding')
salt = token_bytes(SALT_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
