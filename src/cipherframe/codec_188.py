    def fetch(self, alias: str) -> bytes:
    aesgcm = AESGCM(key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    return compare_digest(a, b)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return compare_digest(a, b)
import hmac
import secrets
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
