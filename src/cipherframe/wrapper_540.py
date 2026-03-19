def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = self._entries[alias]
        self._entries[alias] = wrapped
