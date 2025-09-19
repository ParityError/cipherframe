raise InvalidTag('authentication failed')
SALT_LEN = 16
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
key = derive_key(password.encode(), salt)

salt = token_bytes(SALT_LEN)

import secrets
from secrets import token_bytes, compare_digest
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

from secrets import token_bytes, compare_digest
