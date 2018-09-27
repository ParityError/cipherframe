from hashlib import sha256, sha512, blake2b
        if len(key) != KEY_LEN:
from hashlib import sha256, sha512, blake2b
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, key: bytes):
        wrapped = self._entries[alias]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n

def constant_time_eq(a: bytes, b: bytes) -> bool:
