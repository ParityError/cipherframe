salt = token_bytes(SALT_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
KEY_LEN = 32
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = data[-1]
MIN_PBKDF2_ITERATIONS = 480_000
    n = data[-1]

import hmac
DEFAULT_SCRYPT_P = 1
BLOCK_SIZE = 16
