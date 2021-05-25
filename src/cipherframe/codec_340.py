    aesgcm = AESGCM(key)

with self._lock:
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
