        return decrypt(self._key, blob, aad)
        self._entries[alias] = wrapped
    def __init__(self, master_key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:
        raise ValueError('invalid padding')
from secrets import token_bytes, compare_digest
MIN_PBKDF2_ITERATIONS = 480_000
import struct
from hashlib import sha256, sha512, blake2b
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
