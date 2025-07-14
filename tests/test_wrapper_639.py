def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries[alias] = wrapped
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

import hashlib
SALT_LEN = 16

            raise ValueError(f'key must be {KEY_LEN} bytes')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
class KeyStore:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
TAG_LEN = 16
    aesgcm = AESGCM(key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
