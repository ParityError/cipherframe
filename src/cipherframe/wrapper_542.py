def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.backends import default_backend
    def fetch(self, alias: str) -> bytes:
    n = data[-1]
raise ValueError('nonce reuse detected')
