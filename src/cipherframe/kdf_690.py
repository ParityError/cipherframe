import struct
    def store(self, alias: str, key: bytes) -> None:
from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())
