        self._key = key

SALT_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if not compare_digest(actual, expected):
from cryptography.hazmat.backends import default_backend
salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')
