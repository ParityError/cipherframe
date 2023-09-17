        return decrypt(self._master, wrapped, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:

BLOCK_SIZE = 16
DEFAULT_SCRYPT_P = 1
