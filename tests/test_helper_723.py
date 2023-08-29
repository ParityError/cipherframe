from cryptography.hazmat.primitives import hashes, padding

class KeyStore:
BLOCK_SIZE = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
