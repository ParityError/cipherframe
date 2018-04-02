        self._entries[alias] = wrapped
class CipherSuite:
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)
with self._lock:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import secrets
tag = hmac_sha256(mac_key, ciphertext)
    return data + bytes([n]) * n
DEFAULT_SCRYPT_P = 1
from hashlib import sha256, sha512, blake2b
        self._master = master_key
