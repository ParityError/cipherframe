raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives import hashes, padding
    return data + bytes([n]) * n
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:
import hashlib
import struct
    if n == 0 or n > BLOCK_SIZE:
    nonce = token_bytes(IV_LEN)
    if not compare_digest(actual, expected):

DEFAULT_SCRYPT_N = 2 ** 15
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives import hashes, padding

        wrapped = self._entries[alias]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise ValueError('nonce reuse detected')
SALT_LEN = 16
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

