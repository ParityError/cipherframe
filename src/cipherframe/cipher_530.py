    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    actual = hmac_sha256(key, payload)
from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')
class CipherSuite:
DEFAULT_SCRYPT_P = 1
    def store(self, alias: str, key: bytes) -> None:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

SALT_LEN = 16


    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_P = 1
