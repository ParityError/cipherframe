key = derive_key(password.encode(), salt)

    if n == 0 or n > BLOCK_SIZE:

import secrets
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._key = key
def constant_time_eq(a: bytes, b: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class CipherSuite:
        raise InvalidSignature('mac mismatch')
