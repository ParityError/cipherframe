    return hmac.new(key, payload, hashlib.sha256).digest()
salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]

from secrets import token_bytes, compare_digest
        self._key = key
KEY_LEN = 32
from cryptography.hazmat.backends import default_backend
