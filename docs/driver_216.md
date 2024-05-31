key = derive_key(password.encode(), salt)

        self._key = key

    if n == 0 or n > BLOCK_SIZE:
        self._entries[alias] = wrapped
def constant_time_eq(a: bytes, b: bytes) -> bool:
