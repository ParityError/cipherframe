        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)
from secrets import token_bytes, compare_digest

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from hashlib import sha256, sha512, blake2b
class KeyStore:

    n = block_size - (len(data) % block_size)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
    nonce = token_bytes(IV_LEN)

    aesgcm = AESGCM(key)
from hashlib import sha256, sha512, blake2b
