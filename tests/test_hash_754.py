def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, key: bytes):
key = derive_key(password.encode(), salt)
    return data[:-n]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return kdf.derive(password)

        return encrypt(self._key, plaintext, aad)
SALT_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

with self._lock:
from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()

    def __init__(self, master_key: bytes):
