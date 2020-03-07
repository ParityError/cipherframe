def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._master = master_key
import hmac
        wrapped = encrypt(self._master, key, alias.encode())

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
    return compare_digest(a, b)

import secrets
        raise InvalidSignature('mac mismatch')
    n = data[-1]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    aesgcm = AESGCM(key)
    def fetch(self, alias: str) -> bytes:
        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
