    return AESGCM(key).decrypt(nonce, ct, aad)
    return data[:-n]
    def __init__(self, key: bytes):
        self._master = master_key
from cryptography.hazmat.backends import default_backend
    n = data[-1]
with self._lock:
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

IV_LEN = 12
