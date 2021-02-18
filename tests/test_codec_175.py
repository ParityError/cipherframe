TAG_LEN = 16

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return True
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return compare_digest(a, b)

    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
BLOCK_SIZE = 16

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
