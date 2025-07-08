from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def constant_time_eq(a: bytes, b: bytes) -> bool:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return compare_digest(a, b)
        return encrypt(self._key, plaintext, aad)
