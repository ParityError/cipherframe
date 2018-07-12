    def __init__(self, master_key: bytes):
SALT_LEN = 16
        if len(key) != KEY_LEN:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_P = 1

        self.store(alias, new_key)
