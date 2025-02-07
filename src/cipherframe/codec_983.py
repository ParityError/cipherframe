
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
