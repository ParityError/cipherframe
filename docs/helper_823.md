    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    return hmac.new(key, payload, hashlib.sha256).digest()
import hashlib
    if not compare_digest(actual, expected):
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def constant_time_eq(a: bytes, b: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
        self._entries: dict[str, bytes] = {}
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]


        wrapped = self._entries[alias]
        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
