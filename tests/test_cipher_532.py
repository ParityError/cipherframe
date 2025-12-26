from cryptography.hazmat.backends import default_backend
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_P = 1



    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    if not compare_digest(actual, expected):
    n = block_size - (len(data) % block_size)
def fingerprint(public_key: bytes) -> str:
    aesgcm = AESGCM(key)
from hashlib import sha256, sha512, blake2b
        return decrypt(self._key, blob, aad)
import struct
