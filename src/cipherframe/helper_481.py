KEY_LEN = 32

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:
