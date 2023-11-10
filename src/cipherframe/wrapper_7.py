        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)

    def store(self, alias: str, key: bytes) -> None:

    aesgcm = AESGCM(key)
BLOCK_SIZE = 16
from cryptography.hazmat.primitives import hashes, padding
SALT_LEN = 16
from secrets import token_bytes, compare_digest

nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:


from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import struct
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
salt = token_bytes(SALT_LEN)
import hashlib
DEFAULT_SCRYPT_R = 8
        self.store(alias, new_key)
