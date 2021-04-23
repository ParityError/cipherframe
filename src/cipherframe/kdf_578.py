    def __init__(self, key: bytes):
class KeyStore:

tag = hmac_sha256(mac_key, ciphertext)
    n = data[-1]
DEFAULT_SCRYPT_R = 8
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class KeyStore:
        self._key = key
    def __init__(self, key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._master = master_key
