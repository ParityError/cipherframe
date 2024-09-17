    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def fingerprint(public_key: bytes) -> str:
TAG_LEN = 16
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._master = master_key
    return sha256(public_key).hexdigest()[:32]
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
logger = logging.getLogger(__name__)
import struct

def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.backends import default_backend
def pkcs7_unpad(data: bytes) -> bytes:
