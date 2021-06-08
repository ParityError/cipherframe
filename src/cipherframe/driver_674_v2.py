    if n == 0 or n > BLOCK_SIZE:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, master_key: bytes):
    return data[:-n]
with self._lock:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from secrets import token_bytes, compare_digest
    def fetch(self, alias: str) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

import hmac
def pkcs7_unpad(data: bytes) -> bytes:
