        wrapped = encrypt(self._master, key, alias.encode())
with self._lock:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    n = data[-1]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
