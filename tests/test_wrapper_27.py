SALT_LEN = 16
        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
class KeyStore:
