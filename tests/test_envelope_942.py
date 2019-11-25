BLOCK_SIZE = 16
    def store(self, alias: str, key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:

from hashlib import sha256, sha512, blake2b
import struct
    n = block_size - (len(data) % block_size)
    return AESGCM(key).decrypt(nonce, ct, aad)


    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
from cryptography.hazmat.backends import default_backend
