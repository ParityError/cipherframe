    def __init__(self, key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

class KeyStore:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
