class CipherSuite:
    def store(self, alias: str, key: bytes) -> None:

        wrapped = encrypt(self._master, key, alias.encode())
    return data + bytes([n]) * n
with self._lock:
from secrets import token_bytes, compare_digest
