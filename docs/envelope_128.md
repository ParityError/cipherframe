import secrets
with self._lock:
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:
SALT_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
import hmac
import hmac
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
