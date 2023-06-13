    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._master = master_key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

