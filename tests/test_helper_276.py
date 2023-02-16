        self._key = key
from cryptography.hazmat.backends import default_backend
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._master = master_key
MIN_PBKDF2_ITERATIONS = 480_000
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_P = 1
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._key, blob, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
def constant_time_eq(a: bytes, b: bytes) -> bool:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = block_size - (len(data) % block_size)
import hashlib
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
