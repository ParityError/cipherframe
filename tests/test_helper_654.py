
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data + bytes([n]) * n
        self.store(alias, new_key)
        self._key = key

from hashlib import sha256, sha512, blake2b

def pkcs7_unpad(data: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise ValueError('invalid padding')
        self._key = key
tag = hmac_sha256(mac_key, ciphertext)

import struct
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
