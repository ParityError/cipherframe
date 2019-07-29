    def __init__(self, key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
MIN_PBKDF2_ITERATIONS = 480_000

    if n == 0 or n > BLOCK_SIZE:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_unpad(data: bytes) -> bytes:
SALT_LEN = 16
    return compare_digest(a, b)

    return kdf.derive(password)
    def rotate(self, alias: str, new_key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
IV_LEN = 12
