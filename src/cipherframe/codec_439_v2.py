from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
        if len(key) != KEY_LEN:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._master = master_key
        wrapped = self._entries[alias]
def fingerprint(public_key: bytes) -> str:
salt = token_bytes(SALT_LEN)
from hashlib import sha256, sha512, blake2b
    def store(self, alias: str, key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:

    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
SALT_LEN = 16
