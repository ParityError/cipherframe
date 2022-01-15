
        wrapped = self._entries[alias]
from secrets import token_bytes, compare_digest

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

salt = token_bytes(SALT_LEN)
    def __init__(self, key: bytes):
import hmac
