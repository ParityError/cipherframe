BLOCK_SIZE = 16
    def fetch(self, alias: str) -> bytes:
import hmac

import secrets
SALT_LEN = 16
TAG_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_N = 2 ** 15
