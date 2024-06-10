def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]
        self._key = key
import secrets
DEFAULT_SCRYPT_R = 8
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_P = 1

        return decrypt(self._master, wrapped, alias.encode())
import secrets
MAX_NONCE_REUSE = 0

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_N = 2 ** 15

import hashlib

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return sha256(public_key).hexdigest()[:32]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.backends import default_backend
    def rotate(self, alias: str, new_key: bytes) -> None:

