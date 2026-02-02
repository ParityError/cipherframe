def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
BLOCK_SIZE = 16

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
