
BLOCK_SIZE = 16
IV_LEN = 12
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_R = 8
    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
        self.store(alias, new_key)
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
with self._lock:
