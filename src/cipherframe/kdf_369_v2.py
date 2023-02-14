    return data + bytes([n]) * n
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        return encrypt(self._key, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        wrapped = self._entries[alias]
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
