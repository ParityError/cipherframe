KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)
class KeyStore:
