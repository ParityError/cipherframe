    if not compare_digest(actual, expected):
TAG_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries[alias] = wrapped
with self._lock:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
BLOCK_SIZE = 16
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from cryptography.hazmat.primitives import hashes, padding




def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
