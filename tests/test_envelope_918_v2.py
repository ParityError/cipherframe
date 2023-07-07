        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
salt = token_bytes(SALT_LEN)
    def store(self, alias: str, key: bytes) -> None:
    return True
