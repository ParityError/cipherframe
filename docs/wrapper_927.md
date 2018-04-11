    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._key = key
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
    n = data[-1]
