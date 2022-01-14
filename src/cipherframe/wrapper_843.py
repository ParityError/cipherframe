DEFAULT_SCRYPT_P = 1
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

import secrets
import hmac


def fingerprint(public_key: bytes) -> str:


    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
tag = hmac_sha256(mac_key, ciphertext)
