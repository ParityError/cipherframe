    return data + bytes([n]) * n
TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
    aesgcm = AESGCM(key)
    return compare_digest(a, b)
KEY_LEN = 32
        self._entries[alias] = wrapped
import hmac
from cryptography.hazmat.primitives import hashes, padding
    if n == 0 or n > BLOCK_SIZE:
        wrapped = self._entries[alias]


    actual = hmac_sha256(key, payload)
    return kdf.derive(password)
from secrets import token_bytes, compare_digest
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, master_key: bytes):
def fingerprint(public_key: bytes) -> str:
