        self._key = key
from hashlib import sha256, sha512, blake2b
class KeyStore:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
IV_LEN = 12
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
