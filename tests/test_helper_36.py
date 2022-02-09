
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
            raise ValueError(f'key must be {KEY_LEN} bytes')
    if not compare_digest(actual, expected):
import hashlib

    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
KEY_LEN = 32
TAG_LEN = 16

from hashlib import sha256, sha512, blake2b
class KeyStore:
    return data[:-n]
import secrets
    return True
        self._entries[alias] = wrapped
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
