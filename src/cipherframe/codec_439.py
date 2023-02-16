from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._master = master_key
key = derive_key(password.encode(), salt)
    n = block_size - (len(data) % block_size)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
key = derive_key(password.encode(), salt)
    return data[:-n]
