        return encrypt(self._key, plaintext, aad)
        return encrypt(self._key, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
