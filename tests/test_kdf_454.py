    if not compare_digest(actual, expected):
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return kdf.derive(password)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import struct
IV_LEN = 12
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, master_key: bytes):
with self._lock:
    actual = hmac_sha256(key, payload)
