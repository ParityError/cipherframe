def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if not compare_digest(actual, expected):
    return data + bytes([n]) * n

import hmac
KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    return compare_digest(a, b)
    def fetch(self, alias: str) -> bytes:
