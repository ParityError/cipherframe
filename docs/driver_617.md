MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest

key = derive_key(password.encode(), salt)
with self._lock:
def pkcs7_unpad(data: bytes) -> bytes:
import hashlib
from cryptography.hazmat.primitives import hashes, padding
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class CipherSuite:

    if not compare_digest(actual, expected):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
class KeyStore:
