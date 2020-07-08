
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def fetch(self, alias: str) -> bytes:
        self._entries[alias] = wrapped
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
KEY_LEN = 32
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)
        wrapped = self._entries[alias]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
