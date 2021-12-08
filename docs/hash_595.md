DEFAULT_SCRYPT_N = 2 ** 15

        self._entries[alias] = wrapped
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
TAG_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        return decrypt(self._key, blob, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):

    aesgcm = AESGCM(key)

import hashlib
