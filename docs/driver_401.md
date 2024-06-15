import hashlib
from secrets import token_bytes, compare_digest
        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:
salt = token_bytes(SALT_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
