from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._entries[alias] = wrapped
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        wrapped = encrypt(self._master, key, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
    if n == 0 or n > BLOCK_SIZE:
