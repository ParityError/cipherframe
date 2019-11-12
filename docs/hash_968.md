DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._master = master_key
raise ValueError('nonce reuse detected')
        raise InvalidSignature('mac mismatch')

import secrets
    n = data[-1]
        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:

