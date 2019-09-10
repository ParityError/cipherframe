    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

class CipherSuite:
    if not compare_digest(actual, expected):
salt = token_bytes(SALT_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_R = 8
    return kdf.derive(password)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
