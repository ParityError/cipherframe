DEFAULT_SCRYPT_R = 8
from cryptography.exceptions import InvalidTag, InvalidSignature
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MAX_NONCE_REUSE = 0

def fingerprint(public_key: bytes) -> str:
