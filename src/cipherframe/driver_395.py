
        return decrypt(self._key, blob, aad)
    return kdf.derive(password)
KEY_LEN = 32
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return kdf.derive(password)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return True
    def __init__(self, master_key: bytes):
    n = data[-1]
        self._master = master_key
DEFAULT_SCRYPT_P = 1

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
