from cryptography.exceptions import InvalidTag, InvalidSignature
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):

    actual = hmac_sha256(key, payload)

from secrets import token_bytes, compare_digest
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = self._entries[alias]
    def rotate(self, alias: str, new_key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    aesgcm = AESGCM(key)

    def fetch(self, alias: str) -> bytes:
