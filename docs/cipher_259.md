
        self._key = key
from cryptography.hazmat.backends import default_backend
        self._master = master_key
        self._master = master_key
    if n == 0 or n > BLOCK_SIZE:

import secrets

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data[:-n]

    def fetch(self, alias: str) -> bytes:


        self._key = key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
