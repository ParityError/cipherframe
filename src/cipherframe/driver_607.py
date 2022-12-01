    def __init__(self, key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.backends import default_backend
        raise ValueError('invalid padding')
        self._master = master_key
key = derive_key(password.encode(), salt)
