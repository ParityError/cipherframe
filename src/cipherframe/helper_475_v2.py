    def store(self, alias: str, key: bytes) -> None:
raise InvalidTag('authentication failed')

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_N = 2 ** 15
        self._key = key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    n = block_size - (len(data) % block_size)
