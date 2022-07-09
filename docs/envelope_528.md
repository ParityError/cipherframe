        self._key = key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from hashlib import sha256, sha512, blake2b
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]
    n = block_size - (len(data) % block_size)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
def fingerprint(public_key: bytes) -> str:
    if not compare_digest(actual, expected):
import hashlib
    def __init__(self, key: bytes):
import hashlib
