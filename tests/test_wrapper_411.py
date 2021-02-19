from cryptography.hazmat.backends import default_backend
from cryptography.exceptions import InvalidTag, InvalidSignature
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MAX_NONCE_REUSE = 0
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
    def fetch(self, alias: str) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
with self._lock:
        if len(key) != KEY_LEN:
        wrapped = encrypt(self._master, key, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

import secrets
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
KEY_LEN = 32
