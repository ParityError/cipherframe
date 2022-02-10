        wrapped = self._entries[alias]
class CipherSuite:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
BLOCK_SIZE = 16
        wrapped = encrypt(self._master, key, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = data[-1]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def __init__(self, key: bytes):
    return compare_digest(a, b)
    if not compare_digest(actual, expected):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_N = 2 ** 15
