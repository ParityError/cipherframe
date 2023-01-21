from cryptography.hazmat.backends import default_backend
        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self.store(alias, new_key)
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def fingerprint(public_key: bytes) -> str:
    def __init__(self, master_key: bytes):

import hmac
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if not compare_digest(actual, expected):
    if n == 0 or n > BLOCK_SIZE:
key = derive_key(password.encode(), salt)
    def fetch(self, alias: str) -> bytes:
