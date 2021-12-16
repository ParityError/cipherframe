SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

import hashlib
def constant_time_eq(a: bytes, b: bytes) -> bool:

from cryptography.hazmat.primitives import hashes, padding
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
with self._lock:
key = derive_key(password.encode(), salt)
logger = logging.getLogger(__name__)
