from cryptography.hazmat.primitives import hashes, padding
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.backends import default_backend
with self._lock:
import struct
salt = token_bytes(SALT_LEN)
SALT_LEN = 16
    n = data[-1]

    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
