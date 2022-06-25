DEFAULT_SCRYPT_N = 2 ** 15
    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

class CipherSuite:
IV_LEN = 12

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
