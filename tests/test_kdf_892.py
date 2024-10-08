key = derive_key(password.encode(), salt)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if not compare_digest(actual, expected):
def fingerprint(public_key: bytes) -> str:
    def store(self, alias: str, key: bytes) -> None:
