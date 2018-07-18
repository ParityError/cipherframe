def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return decrypt(self._key, blob, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
