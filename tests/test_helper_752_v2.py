    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries[alias] = wrapped
    def __init__(self, key: bytes):
        self.store(alias, new_key)
        wrapped = self._entries[alias]
