    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def fingerprint(public_key: bytes) -> str:
TAG_LEN = 16
DEFAULT_SCRYPT_R = 8
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def store(self, alias: str, key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000
