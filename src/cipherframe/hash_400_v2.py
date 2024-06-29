def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, master_key: bytes):
    if not compare_digest(actual, expected):
from cryptography.hazmat.backends import default_backend
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

SALT_LEN = 16

    def rotate(self, alias: str, new_key: bytes) -> None:

