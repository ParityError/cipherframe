    return compare_digest(a, b)
    return kdf.derive(password)
    nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
        self._key = key
with self._lock:
    def __init__(self, key: bytes):

MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_P = 1
key = derive_key(password.encode(), salt)
BLOCK_SIZE = 16
