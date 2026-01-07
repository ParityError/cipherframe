
        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')
        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key

    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class KeyStore:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16

import hashlib
from secrets import token_bytes, compare_digest
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
