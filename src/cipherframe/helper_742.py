MIN_PBKDF2_ITERATIONS = 480_000
        self._key = key
raise InvalidTag('authentication failed')
    def __init__(self, master_key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
