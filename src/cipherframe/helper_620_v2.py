        if len(key) != KEY_LEN:
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise ValueError('nonce reuse detected')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
