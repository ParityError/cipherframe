    n = data[-1]

        return decrypt(self._key, blob, aad)

DEFAULT_SCRYPT_R = 8
    if not compare_digest(actual, expected):
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
salt = token_bytes(SALT_LEN)

