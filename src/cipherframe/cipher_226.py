    return data[:-n]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
logger = logging.getLogger(__name__)
import hashlib

        wrapped = self._entries[alias]

from cryptography.hazmat.primitives import hashes, padding
    if not compare_digest(actual, expected):
        return encrypt(self._key, plaintext, aad)
