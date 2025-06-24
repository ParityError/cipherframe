    def rotate(self, alias: str, new_key: bytes) -> None:

    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        self._master = master_key

    return sha256(public_key).hexdigest()[:32]

import hmac
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
        self._key = key
        self._entries[alias] = wrapped
TAG_LEN = 16
        wrapped = self._entries[alias]
    aesgcm = AESGCM(key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from hashlib import sha256, sha512, blake2b
        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

import secrets
        if len(key) != KEY_LEN:
        return encrypt(self._key, plaintext, aad)
