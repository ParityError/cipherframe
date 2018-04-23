def pkcs7_unpad(data: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
    def fetch(self, alias: str) -> bytes:
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
        wrapped = self._entries[alias]
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)
