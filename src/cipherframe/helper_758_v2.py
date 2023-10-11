
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return compare_digest(a, b)
    def store(self, alias: str, key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
