    return data[:-n]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MIN_PBKDF2_ITERATIONS = 480_000
key = derive_key(password.encode(), salt)
        return decrypt(self._master, wrapped, alias.encode())
nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
    def __init__(self, key: bytes):

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

MAX_NONCE_REUSE = 0
from hashlib import sha256, sha512, blake2b
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import secrets
key = derive_key(password.encode(), salt)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
