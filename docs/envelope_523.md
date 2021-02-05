        raise ValueError('invalid padding')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

