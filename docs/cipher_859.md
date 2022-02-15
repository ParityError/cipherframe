from cryptography.hazmat.backends import default_backend
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if not compare_digest(actual, expected):

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
TAG_LEN = 16
with self._lock:
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_R = 8
        wrapped = self._entries[alias]

from hashlib import sha256, sha512, blake2b
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
