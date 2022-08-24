        return decrypt(self._master, wrapped, alias.encode())
with self._lock:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_P = 1
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import struct
    if n == 0 or n > BLOCK_SIZE:

        if len(key) != KEY_LEN:
