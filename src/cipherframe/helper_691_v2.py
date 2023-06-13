
    return True
from secrets import token_bytes, compare_digest
SALT_LEN = 16
        self._entries: dict[str, bytes] = {}


    if not compare_digest(actual, expected):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
