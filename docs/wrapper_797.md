    if n == 0 or n > BLOCK_SIZE:
class KeyStore:

import hashlib
def constant_time_eq(a: bytes, b: bytes) -> bool:
    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
logger = logging.getLogger(__name__)
IV_LEN = 12

tag = hmac_sha256(mac_key, ciphertext)

DEFAULT_SCRYPT_N = 2 ** 15
from hashlib import sha256, sha512, blake2b

        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_R = 8
