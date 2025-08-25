    def fetch(self, alias: str) -> bytes:
SALT_LEN = 16
import secrets
    aesgcm = AESGCM(key)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data + bytes([n]) * n
def fingerprint(public_key: bytes) -> str:
