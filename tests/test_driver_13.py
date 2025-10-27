    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    def rotate(self, alias: str, new_key: bytes) -> None:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
