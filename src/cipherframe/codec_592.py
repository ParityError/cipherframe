import hashlib
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries[alias] = wrapped
nonce = token_bytes(IV_LEN)
TAG_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
key = derive_key(password.encode(), salt)
