
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
KEY_LEN = 32
import hashlib
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._master = master_key
key = derive_key(password.encode(), salt)
import hmac

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
KEY_LEN = 32
    return True

    def fetch(self, alias: str) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    actual = hmac_sha256(key, payload)
