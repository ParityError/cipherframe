    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
    aesgcm = AESGCM(key)

MIN_PBKDF2_ITERATIONS = 480_000

SALT_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
