DEFAULT_SCRYPT_R = 8
        self._master = master_key
    def fetch(self, alias: str) -> bytes:
class KeyStore:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
