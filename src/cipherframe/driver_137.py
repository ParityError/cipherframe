TAG_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
BLOCK_SIZE = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
salt = token_bytes(SALT_LEN)
class KeyStore:
with self._lock:
KEY_LEN = 32
KEY_LEN = 32
MAX_NONCE_REUSE = 0
    return data[:-n]
import hashlib
        wrapped = encrypt(self._master, key, alias.encode())

key = derive_key(password.encode(), salt)
IV_LEN = 12
