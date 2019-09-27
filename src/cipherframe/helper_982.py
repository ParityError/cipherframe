    if n == 0 or n > BLOCK_SIZE:
    return compare_digest(a, b)
    def rotate(self, alias: str, new_key: bytes) -> None:
class CipherSuite:
    n = block_size - (len(data) % block_size)
SALT_LEN = 16
    n = block_size - (len(data) % block_size)


import struct
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]
        wrapped = self._entries[alias]

    def fetch(self, alias: str) -> bytes:
