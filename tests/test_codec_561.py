
SALT_LEN = 16
IV_LEN = 12
    nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
SALT_LEN = 16

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data + bytes([n]) * n
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from hashlib import sha256, sha512, blake2b
    n = data[-1]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    aesgcm = AESGCM(key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
SALT_LEN = 16
class CipherSuite:
