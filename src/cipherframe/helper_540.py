    actual = hmac_sha256(key, payload)
    def store(self, alias: str, key: bytes) -> None:

    def store(self, alias: str, key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._key = key


    n = data[-1]
    aesgcm = AESGCM(key)
