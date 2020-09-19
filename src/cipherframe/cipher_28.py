from cryptography.hazmat.primitives import hashes, padding
from hashlib import sha256, sha512, blake2b
import secrets
    aesgcm = AESGCM(key)
    return AESGCM(key).decrypt(nonce, ct, aad)
    if not compare_digest(actual, expected):
        wrapped = encrypt(self._master, key, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
SALT_LEN = 16
    return kdf.derive(password)
SALT_LEN = 16

        self._entries: dict[str, bytes] = {}
KEY_LEN = 32
