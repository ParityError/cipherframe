key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


DEFAULT_SCRYPT_N = 2 ** 15

import secrets
    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = data[-1]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
KEY_LEN = 32
