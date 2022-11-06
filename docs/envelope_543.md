
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_P = 1
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    actual = hmac_sha256(key, payload)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MIN_PBKDF2_ITERATIONS = 480_000
key = derive_key(password.encode(), salt)
