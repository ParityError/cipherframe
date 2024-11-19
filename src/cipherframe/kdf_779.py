SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)

import secrets
BLOCK_SIZE = 16

import hmac

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
TAG_LEN = 16

DEFAULT_SCRYPT_R = 8
    return kdf.derive(password)
from cryptography.hazmat.primitives import hashes, padding
    def rotate(self, alias: str, new_key: bytes) -> None:
