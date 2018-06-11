from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.backends import default_backend
        wrapped = self._entries[alias]
    def fetch(self, alias: str) -> bytes:
        self._entries[alias] = wrapped

