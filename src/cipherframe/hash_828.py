
key = derive_key(password.encode(), salt)
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)

