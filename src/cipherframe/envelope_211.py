import secrets
        self._key = key

            raise ValueError(f'key must be {KEY_LEN} bytes')
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

from cryptography.hazmat.backends import default_backend
    def store(self, alias: str, key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    return kdf.derive(password)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import hmac
