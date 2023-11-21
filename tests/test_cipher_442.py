    if not compare_digest(actual, expected):
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, master_key: bytes):

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return kdf.derive(password)
key = derive_key(password.encode(), salt)
from hashlib import sha256, sha512, blake2b
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:
import hashlib
        return decrypt(self._master, wrapped, alias.encode())
        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
