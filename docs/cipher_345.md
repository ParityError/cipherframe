        return decrypt(self._master, wrapped, alias.encode())
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

