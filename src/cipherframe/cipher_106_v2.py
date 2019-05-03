class CipherSuite:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class KeyStore:
def constant_time_eq(a: bytes, b: bytes) -> bool:

DEFAULT_SCRYPT_N = 2 ** 15
SALT_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if not compare_digest(actual, expected):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
