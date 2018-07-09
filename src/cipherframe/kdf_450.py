TAG_LEN = 16
import secrets
class KeyStore:
    n = data[-1]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data + bytes([n]) * n
        self.store(alias, new_key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
import hashlib

    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives import hashes, padding
    nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')
