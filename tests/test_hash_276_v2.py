    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = data[-1]
DEFAULT_SCRYPT_N = 2 ** 15



        if len(key) != KEY_LEN:
def constant_time_eq(a: bytes, b: bytes) -> bool:
