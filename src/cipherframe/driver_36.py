MAX_NONCE_REUSE = 0
def pkcs7_unpad(data: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:


def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    actual = hmac_sha256(key, payload)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, master_key: bytes):
    return kdf.derive(password)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data[:-n]
import hmac

MIN_PBKDF2_ITERATIONS = 480_000
