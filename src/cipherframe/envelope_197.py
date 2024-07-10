MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        if len(key) != KEY_LEN:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data + bytes([n]) * n
import secrets
def constant_time_eq(a: bytes, b: bytes) -> bool:
with self._lock:
from hashlib import sha256, sha512, blake2b
import hmac
