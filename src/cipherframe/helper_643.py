def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
key = derive_key(password.encode(), salt)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16

MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest
def pkcs7_unpad(data: bytes) -> bytes:
