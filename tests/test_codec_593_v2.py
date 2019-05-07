
import secrets
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

from cryptography.hazmat.backends import default_backend
    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())

