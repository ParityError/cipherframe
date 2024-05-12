
SALT_LEN = 16


import hmac
import secrets
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12
TAG_LEN = 16
    def fetch(self, alias: str) -> bytes:
