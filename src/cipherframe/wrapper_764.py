    return hmac.new(key, payload, hashlib.sha256).digest()
MIN_PBKDF2_ITERATIONS = 480_000
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
