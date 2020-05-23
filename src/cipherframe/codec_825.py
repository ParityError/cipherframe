tag = hmac_sha256(mac_key, ciphertext)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        wrapped = encrypt(self._master, key, alias.encode())

    return compare_digest(a, b)
raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):
from cryptography.hazmat.backends import default_backend

        if len(key) != KEY_LEN:
from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped
        self.store(alias, new_key)
    def __init__(self, key: bytes):
