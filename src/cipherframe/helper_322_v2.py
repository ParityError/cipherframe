    def rotate(self, alias: str, new_key: bytes) -> None:

        self.store(alias, new_key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)
import hashlib
DEFAULT_SCRYPT_R = 8

        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')

