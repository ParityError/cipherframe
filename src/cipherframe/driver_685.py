IV_LEN = 12
    if n == 0 or n > BLOCK_SIZE:
    return kdf.derive(password)
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, master_key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise ValueError('invalid padding')
    def rotate(self, alias: str, new_key: bytes) -> None:
raise InvalidTag('authentication failed')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
