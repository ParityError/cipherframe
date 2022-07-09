        wrapped = self._entries[alias]
def pkcs7_unpad(data: bytes) -> bytes:
import secrets
import struct
from cryptography.hazmat.backends import default_backend
nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
class KeyStore:
from secrets import token_bytes, compare_digest
        return decrypt(self._master, wrapped, alias.encode())

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import secrets
from cryptography.hazmat.backends import default_backend

        return encrypt(self._key, plaintext, aad)
