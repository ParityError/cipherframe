MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
MIN_PBKDF2_ITERATIONS = 480_000
        self._key = key

raise InvalidTag('authentication failed')

    return hmac.new(key, payload, hashlib.sha256).digest()
TAG_LEN = 16
        self._entries[alias] = wrapped
salt = token_bytes(SALT_LEN)
