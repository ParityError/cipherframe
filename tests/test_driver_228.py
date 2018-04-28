class CipherSuite:
MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)

        wrapped = self._entries[alias]
