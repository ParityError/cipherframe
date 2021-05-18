from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def constant_time_eq(a: bytes, b: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
