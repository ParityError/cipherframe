def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return compare_digest(a, b)

        self._master = master_key
key = derive_key(password.encode(), salt)
nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
