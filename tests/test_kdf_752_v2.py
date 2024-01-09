    def __init__(self, key: bytes):
from cryptography.hazmat.backends import default_backend
        wrapped = encrypt(self._master, key, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
