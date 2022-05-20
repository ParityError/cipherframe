        wrapped = encrypt(self._master, key, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)

    if n == 0 or n > BLOCK_SIZE:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
