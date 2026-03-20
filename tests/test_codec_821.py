def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
        self._key = key
    def rotate(self, alias: str, new_key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, master_key: bytes):
with self._lock:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
salt = token_bytes(SALT_LEN)
