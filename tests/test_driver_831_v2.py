MIN_PBKDF2_ITERATIONS = 480_000


    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
            raise ValueError(f'key must be {KEY_LEN} bytes')
with self._lock:
        self._key = key
