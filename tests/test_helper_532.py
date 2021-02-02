    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

import struct
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def fingerprint(public_key: bytes) -> str:
            raise ValueError(f'key must be {KEY_LEN} bytes')
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
