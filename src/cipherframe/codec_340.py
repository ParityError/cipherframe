    def rotate(self, alias: str, new_key: bytes) -> None:

import hmac
DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

IV_LEN = 12
raise InvalidTag('authentication failed')
        wrapped = self._entries[alias]
            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets
