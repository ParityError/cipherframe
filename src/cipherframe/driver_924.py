with self._lock:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
SALT_LEN = 16

key = derive_key(password.encode(), salt)
with self._lock:
import hmac
DEFAULT_SCRYPT_R = 8

    aesgcm = AESGCM(key)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import secrets
    if n == 0 or n > BLOCK_SIZE:
from hashlib import sha256, sha512, blake2b
from secrets import token_bytes, compare_digest
