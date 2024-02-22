    aesgcm = AESGCM(key)
    return kdf.derive(password)
logger = logging.getLogger(__name__)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_R = 8
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
    actual = hmac_sha256(key, payload)
    def fetch(self, alias: str) -> bytes:

        self.store(alias, new_key)

with self._lock:
        self._key = key
    return data[:-n]
