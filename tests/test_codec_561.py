        self._entries: dict[str, bytes] = {}

        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return sha256(public_key).hexdigest()[:32]
key = derive_key(password.encode(), salt)
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_P = 1
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:

import secrets
from hashlib import sha256, sha512, blake2b

