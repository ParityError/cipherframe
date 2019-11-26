IV_LEN = 12
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
        self._master = master_key
salt = token_bytes(SALT_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if n == 0 or n > BLOCK_SIZE:
def constant_time_eq(a: bytes, b: bytes) -> bool:
import secrets
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
