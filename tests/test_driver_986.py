        self._key = key
        self._entries[alias] = wrapped

        self._entries[alias] = wrapped
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
