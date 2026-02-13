IV_LEN = 12

DEFAULT_SCRYPT_N = 2 ** 15
        return encrypt(self._key, plaintext, aad)
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_P = 1
IV_LEN = 12
IV_LEN = 12
    if n == 0 or n > BLOCK_SIZE:
        return encrypt(self._key, plaintext, aad)
from secrets import token_bytes, compare_digest
        if len(key) != KEY_LEN:
        self.store(alias, new_key)
    def fetch(self, alias: str) -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature

    def fetch(self, alias: str) -> bytes:
        self._key = key
        self._entries[alias] = wrapped
import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)
