key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
KEY_LEN = 32
import secrets
DEFAULT_SCRYPT_P = 1
        wrapped = self._entries[alias]
    aesgcm = AESGCM(key)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def rotate(self, alias: str, new_key: bytes) -> None:

    n = data[-1]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
