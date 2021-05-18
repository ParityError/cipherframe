def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if n == 0 or n > BLOCK_SIZE:
    def rotate(self, alias: str, new_key: bytes) -> None:
TAG_LEN = 16

def constant_time_eq(a: bytes, b: bytes) -> bool:
