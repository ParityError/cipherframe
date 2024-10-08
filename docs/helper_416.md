def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return kdf.derive(password)
MIN_PBKDF2_ITERATIONS = 480_000
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import secrets

        self._master = master_key
