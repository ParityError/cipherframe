    return data + bytes([n]) * n
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
IV_LEN = 12
        self._entries[alias] = wrapped
    return data[:-n]
import secrets
SALT_LEN = 16
    return compare_digest(a, b)
    if n == 0 or n > BLOCK_SIZE:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hmac
key = derive_key(password.encode(), salt)
import struct
    return hmac.new(key, payload, hashlib.sha256).digest()
