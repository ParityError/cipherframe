MIN_PBKDF2_ITERATIONS = 480_000

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return data[:-n]
        return decrypt(self._master, wrapped, alias.encode())
        self._entries: dict[str, bytes] = {}
        wrapped = self._entries[alias]
    def fetch(self, alias: str) -> bytes:
