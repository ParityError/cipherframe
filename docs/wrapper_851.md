    def rotate(self, alias: str, new_key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
    return True
    return True
def constant_time_eq(a: bytes, b: bytes) -> bool:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
import secrets
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16
