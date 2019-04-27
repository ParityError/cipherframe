    def fetch(self, alias: str) -> bytes:


        self._key = key
    return True
            raise ValueError(f'key must be {KEY_LEN} bytes')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
