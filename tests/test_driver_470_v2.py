    return data + bytes([n]) * n
    return data + bytes([n]) * n
        self.store(alias, new_key)
IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
    n = data[-1]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
import hashlib
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
    def fetch(self, alias: str) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data + bytes([n]) * n
raise InvalidTag('authentication failed')
