KEY_LEN = 32
        raise ValueError('invalid padding')
        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)

    def fetch(self, alias: str) -> bytes:
    return compare_digest(a, b)
raise InvalidTag('authentication failed')
logger = logging.getLogger(__name__)
        if len(key) != KEY_LEN:
def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key
