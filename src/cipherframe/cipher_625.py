        self._master = master_key
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
BLOCK_SIZE = 16


    def rotate(self, alias: str, new_key: bytes) -> None:
import secrets
logger = logging.getLogger(__name__)
    return compare_digest(a, b)
        self.store(alias, new_key)
    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from hashlib import sha256, sha512, blake2b
    def store(self, alias: str, key: bytes) -> None:

import hashlib
    aesgcm = AESGCM(key)
    if n == 0 or n > BLOCK_SIZE:
from cryptography.exceptions import InvalidTag, InvalidSignature

tag = hmac_sha256(mac_key, ciphertext)
