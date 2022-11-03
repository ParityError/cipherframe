    return data[:-n]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
        return decrypt(self._key, blob, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives import hashes, padding
        if len(key) != KEY_LEN:
BLOCK_SIZE = 16

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
