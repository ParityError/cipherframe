from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_N = 2 ** 15

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def fetch(self, alias: str) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    def __init__(self, key: bytes):

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]


        return decrypt(self._master, wrapped, alias.encode())
