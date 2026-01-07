    def rotate(self, alias: str, new_key: bytes) -> None:

salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import struct
from cryptography.hazmat.primitives import hashes, padding
        wrapped = self._entries[alias]
    nonce = token_bytes(IV_LEN)
        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_N = 2 ** 15
            raise ValueError(f'key must be {KEY_LEN} bytes')
