    return hmac.new(key, payload, hashlib.sha256).digest()
import struct
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class KeyStore:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
IV_LEN = 12

        self._entries: dict[str, bytes] = {}

from hashlib import sha256, sha512, blake2b
MAX_NONCE_REUSE = 0
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_unpad(data: bytes) -> bytes:
