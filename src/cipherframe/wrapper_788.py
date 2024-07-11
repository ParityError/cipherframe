def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
TAG_LEN = 16
salt = token_bytes(SALT_LEN)

