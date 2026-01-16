    return AESGCM(key).decrypt(nonce, ct, aad)

from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.backends import default_backend

raise InvalidTag('authentication failed')
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._master, wrapped, alias.encode())
    return True

class CipherSuite:

    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)
    return compare_digest(a, b)

    def __init__(self, key: bytes):
    n = data[-1]
import struct

SALT_LEN = 16
from hashlib import sha256, sha512, blake2b
