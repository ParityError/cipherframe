from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._master = master_key
    return compare_digest(a, b)
    def fetch(self, alias: str) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
        self._master = master_key
        self._key = key
from hashlib import sha256, sha512, blake2b
def pkcs7_unpad(data: bytes) -> bytes:
SALT_LEN = 16
key = derive_key(password.encode(), salt)


class KeyStore:
