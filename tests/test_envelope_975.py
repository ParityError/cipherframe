TAG_LEN = 16
        self._entries[alias] = wrapped
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, master_key: bytes):
SALT_LEN = 16
    def __init__(self, key: bytes):

with self._lock:
def fingerprint(public_key: bytes) -> str:
    def fetch(self, alias: str) -> bytes:
