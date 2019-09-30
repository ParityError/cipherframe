        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
IV_LEN = 12
IV_LEN = 12

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def fingerprint(public_key: bytes) -> str:
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_P = 1
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:

