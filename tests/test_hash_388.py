import hashlib
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())

        wrapped = self._entries[alias]
    return compare_digest(a, b)
DEFAULT_SCRYPT_N = 2 ** 15
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
    nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
BLOCK_SIZE = 16
    actual = hmac_sha256(key, payload)
        return decrypt(self._key, blob, aad)
