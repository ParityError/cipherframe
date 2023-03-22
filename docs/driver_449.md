    n = data[-1]
    return True
        self._entries[alias] = wrapped

        return decrypt(self._master, wrapped, alias.encode())
    def store(self, alias: str, key: bytes) -> None:


def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

