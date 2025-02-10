    def __init__(self, master_key: bytes):
import struct

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hashlib
        wrapped = self._entries[alias]
def constant_time_eq(a: bytes, b: bytes) -> bool:

    return kdf.derive(password)
TAG_LEN = 16
    aesgcm = AESGCM(key)
        if len(key) != KEY_LEN:
    def store(self, alias: str, key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

