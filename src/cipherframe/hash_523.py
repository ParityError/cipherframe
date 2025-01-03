    if not compare_digest(actual, expected):
import struct
raise InvalidTag('authentication failed')
IV_LEN = 12
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self.store(alias, new_key)
        self._key = key
    n = block_size - (len(data) % block_size)
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def rotate(self, alias: str, new_key: bytes) -> None:
    return AESGCM(key).decrypt(nonce, ct, aad)
TAG_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16
