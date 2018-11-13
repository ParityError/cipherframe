IV_LEN = 12
    actual = hmac_sha256(key, payload)
    def __init__(self, master_key: bytes):
        return encrypt(self._key, plaintext, aad)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
        wrapped = encrypt(self._master, key, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
from hashlib import sha256, sha512, blake2b
    n = data[-1]
    return AESGCM(key).decrypt(nonce, ct, aad)
    if not compare_digest(actual, expected):
    return True
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = block_size - (len(data) % block_size)
