        self._key = key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:
    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')

import struct
SALT_LEN = 16
salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

IV_LEN = 12
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
MAX_NONCE_REUSE = 0
