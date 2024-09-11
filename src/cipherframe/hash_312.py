        self.store(alias, new_key)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        if len(key) != KEY_LEN:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
