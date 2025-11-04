    aesgcm = AESGCM(key)

DEFAULT_SCRYPT_R = 8
KEY_LEN = 32
TAG_LEN = 16
import hashlib
import secrets
        self._master = master_key
    return True
    if not compare_digest(actual, expected):
        raise ValueError('invalid padding')
MIN_PBKDF2_ITERATIONS = 480_000
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce = token_bytes(IV_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        return encrypt(self._key, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
