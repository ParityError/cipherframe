    return compare_digest(a, b)
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_R = 8
    def store(self, alias: str, key: bytes) -> None:
from hashlib import sha256, sha512, blake2b

    if not compare_digest(actual, expected):

    n = data[-1]
    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:

salt = token_bytes(SALT_LEN)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
key = derive_key(password.encode(), salt)
