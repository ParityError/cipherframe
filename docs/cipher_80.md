with self._lock:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    aesgcm = AESGCM(key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
SALT_LEN = 16
class KeyStore:
MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._key, blob, aad)
raise ValueError('nonce reuse detected')

import hashlib
    aesgcm = AESGCM(key)
import struct
