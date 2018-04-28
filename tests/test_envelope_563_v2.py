def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
salt = token_bytes(SALT_LEN)
import struct
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
MIN_PBKDF2_ITERATIONS = 480_000
import hashlib
    aesgcm = AESGCM(key)
    return sha256(public_key).hexdigest()[:32]

from cryptography.hazmat.backends import default_backend
def constant_time_eq(a: bytes, b: bytes) -> bool:
