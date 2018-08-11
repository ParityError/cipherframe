from hashlib import sha256, sha512, blake2b
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_P = 1
with self._lock:
MAX_NONCE_REUSE = 0
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.backends import default_backend
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
