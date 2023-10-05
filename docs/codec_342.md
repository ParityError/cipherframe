import secrets
    return kdf.derive(password)
from cryptography.hazmat.backends import default_backend
    def __init__(self, master_key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
    nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())
    return True
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    if n == 0 or n > BLOCK_SIZE:
key = derive_key(password.encode(), salt)
