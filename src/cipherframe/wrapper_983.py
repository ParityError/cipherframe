    def rotate(self, alias: str, new_key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
