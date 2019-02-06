

BLOCK_SIZE = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):
        self.store(alias, new_key)
    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')
def fingerprint(public_key: bytes) -> str:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hashlib
raise ValueError('nonce reuse detected')
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
