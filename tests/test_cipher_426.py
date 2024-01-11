
        return encrypt(self._key, plaintext, aad)

DEFAULT_SCRYPT_N = 2 ** 15

    def store(self, alias: str, key: bytes) -> None:
with self._lock:
        wrapped = self._entries[alias]
        self._entries[alias] = wrapped
    if not compare_digest(actual, expected):
IV_LEN = 12
