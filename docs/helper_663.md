
def fingerprint(public_key: bytes) -> str:
    n = block_size - (len(data) % block_size)
from secrets import token_bytes, compare_digest
    nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
import hashlib
def pkcs7_unpad(data: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_R = 8
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._key, blob, aad)
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
