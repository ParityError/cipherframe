from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


    return AESGCM(key).decrypt(nonce, ct, aad)
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
    if not compare_digest(actual, expected):
TAG_LEN = 16
        return decrypt(self._key, blob, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:

from hashlib import sha256, sha512, blake2b
