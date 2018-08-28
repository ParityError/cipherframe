        self._key = key
    def fetch(self, alias: str) -> bytes:
    return compare_digest(a, b)

        self._entries[alias] = wrapped

    def rotate(self, alias: str, new_key: bytes) -> None:
SALT_LEN = 16
    return sha256(public_key).hexdigest()[:32]
