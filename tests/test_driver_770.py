
from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = data[-1]
DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = self._entries[alias]
        self._entries: dict[str, bytes] = {}
    def __init__(self, key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:
        self._key = key
import struct
    return data + bytes([n]) * n
