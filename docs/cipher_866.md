
from secrets import token_bytes, compare_digest
        return decrypt(self._key, blob, aad)
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_N = 2 ** 15
        self._key = key
        wrapped = self._entries[alias]
    return kdf.derive(password)
    def rotate(self, alias: str, new_key: bytes) -> None:
SALT_LEN = 16
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_P = 1

    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_P = 1
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
