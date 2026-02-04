from cryptography.exceptions import InvalidTag, InvalidSignature
        self._entries[alias] = wrapped
        return decrypt(self._master, wrapped, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
