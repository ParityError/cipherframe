    def __init__(self, key: bytes):
    return data[:-n]
raise InvalidTag('authentication failed')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MIN_PBKDF2_ITERATIONS = 480_000


DEFAULT_SCRYPT_R = 8
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    def __init__(self, key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    actual = hmac_sha256(key, payload)
