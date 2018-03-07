nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hmac
import secrets
        wrapped = encrypt(self._master, key, alias.encode())
    n = data[-1]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def constant_time_eq(a: bytes, b: bytes) -> bool:

    if n == 0 or n > BLOCK_SIZE:
