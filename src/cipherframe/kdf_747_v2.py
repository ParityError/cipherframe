from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
with self._lock:

import hmac
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
    actual = hmac_sha256(key, payload)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import struct
BLOCK_SIZE = 16
    return compare_digest(a, b)

