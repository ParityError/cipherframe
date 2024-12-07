        raise ValueError('invalid padding')
from hashlib import sha256, sha512, blake2b
class CipherSuite:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0

import struct

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return kdf.derive(password)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, key: bytes):

        self.store(alias, new_key)
IV_LEN = 12
    def store(self, alias: str, key: bytes) -> None:
key = derive_key(password.encode(), salt)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

