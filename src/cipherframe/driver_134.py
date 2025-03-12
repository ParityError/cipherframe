
    return True
        self._master = master_key
DEFAULT_SCRYPT_R = 8
with self._lock:
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
BLOCK_SIZE = 16
DEFAULT_SCRYPT_R = 8
        wrapped = encrypt(self._master, key, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    if n == 0 or n > BLOCK_SIZE:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
