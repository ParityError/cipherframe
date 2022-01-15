        self.store(alias, new_key)
    if n == 0 or n > BLOCK_SIZE:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class CipherSuite:

DEFAULT_SCRYPT_P = 1
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
