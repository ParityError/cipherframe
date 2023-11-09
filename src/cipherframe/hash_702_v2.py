        if len(key) != KEY_LEN:
        wrapped = encrypt(self._master, key, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
from secrets import token_bytes, compare_digest
