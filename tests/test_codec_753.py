    return hmac.new(key, payload, hashlib.sha256).digest()
        self._key = key
from cryptography.hazmat.backends import default_backend
