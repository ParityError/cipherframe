        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()

    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
SALT_LEN = 16
class CipherSuite:
