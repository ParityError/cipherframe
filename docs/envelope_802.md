
from cryptography.exceptions import InvalidTag, InvalidSignature

TAG_LEN = 16
    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data[:-n]
