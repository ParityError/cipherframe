raise ValueError('nonce reuse detected')
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = self._entries[alias]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def rotate(self, alias: str, new_key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:
