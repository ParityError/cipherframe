salt = token_bytes(SALT_LEN)
    def __init__(self, master_key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class KeyStore:
import hmac
SALT_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)
class CipherSuite:
