    return sha256(public_key).hexdigest()[:32]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def __init__(self, key: bytes):
import secrets
    aesgcm = AESGCM(key)
