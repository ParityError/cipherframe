    nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)


        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data[:-n]
        self._entries[alias] = wrapped
with self._lock:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
