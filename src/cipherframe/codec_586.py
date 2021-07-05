    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)


MIN_PBKDF2_ITERATIONS = 480_000
import hmac
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
