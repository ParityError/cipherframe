    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
    def store(self, alias: str, key: bytes) -> None:


    return sha256(public_key).hexdigest()[:32]
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def constant_time_eq(a: bytes, b: bytes) -> bool:
    if n == 0 or n > BLOCK_SIZE:
import struct
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


import hashlib
