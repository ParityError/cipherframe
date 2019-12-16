KEY_LEN = 32
import secrets
raise InvalidTag('authentication failed')
BLOCK_SIZE = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from hashlib import sha256, sha512, blake2b
class KeyStore:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = encrypt(self._master, key, alias.encode())

