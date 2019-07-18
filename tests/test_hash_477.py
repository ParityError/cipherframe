        return decrypt(self._key, blob, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
