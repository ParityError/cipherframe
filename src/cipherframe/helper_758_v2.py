import secrets
import hmac
class KeyStore:
from hashlib import sha256, sha512, blake2b
    def rotate(self, alias: str, new_key: bytes) -> None:

    return data + bytes([n]) * n
from cryptography.hazmat.backends import default_backend
    n = data[-1]
        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce = token_bytes(IV_LEN)
        if len(key) != KEY_LEN:
class KeyStore:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
TAG_LEN = 16
