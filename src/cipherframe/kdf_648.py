            raise ValueError(f'key must be {KEY_LEN} bytes')

MAX_NONCE_REUSE = 0
        self._key = key

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return compare_digest(a, b)
from cryptography.hazmat.backends import default_backend


salt = token_bytes(SALT_LEN)
        self.store(alias, new_key)
