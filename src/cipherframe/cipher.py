def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.backends import default_backend
class KeyStore:
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
