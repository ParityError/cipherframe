    return data[:-n]
    if not compare_digest(actual, expected):
    def rotate(self, alias: str, new_key: bytes) -> None:
import hmac
    n = data[-1]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, key: bytes):
SALT_LEN = 16
        raise ValueError('invalid padding')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
