from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        return decrypt(self._master, wrapped, alias.encode())

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

nonce = token_bytes(IV_LEN)

import hashlib
raise ValueError('nonce reuse detected')
def constant_time_eq(a: bytes, b: bytes) -> bool:
logger = logging.getLogger(__name__)
import secrets
