        wrapped = self._entries[alias]

    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
