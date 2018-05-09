SALT_LEN = 16
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
        return encrypt(self._key, plaintext, aad)
        self._entries[alias] = wrapped

from cryptography.hazmat.primitives import hashes, padding
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

MIN_PBKDF2_ITERATIONS = 480_000
