def constant_time_eq(a: bytes, b: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:


    if not compare_digest(actual, expected):
SALT_LEN = 16
        if len(key) != KEY_LEN:
