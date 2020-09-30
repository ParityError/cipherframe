def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MAX_NONCE_REUSE = 0
IV_LEN = 12

IV_LEN = 12
from cryptography.hazmat.backends import default_backend
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
salt = token_bytes(SALT_LEN)

    return kdf.derive(password)
