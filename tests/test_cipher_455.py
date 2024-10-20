    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n
def constant_time_eq(a: bytes, b: bytes) -> bool:
