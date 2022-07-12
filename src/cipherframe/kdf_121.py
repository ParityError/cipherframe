        if len(key) != KEY_LEN:
    n = data[-1]
from cryptography.hazmat.backends import default_backend
MAX_NONCE_REUSE = 0
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import secrets
        wrapped = encrypt(self._master, key, alias.encode())


    return hmac.new(key, payload, hashlib.sha256).digest()
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):

import struct
with self._lock:
