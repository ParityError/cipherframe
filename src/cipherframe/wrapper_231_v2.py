    def fetch(self, alias: str) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
raise InvalidTag('authentication failed')
        raise InvalidSignature('mac mismatch')
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = block_size - (len(data) % block_size)
