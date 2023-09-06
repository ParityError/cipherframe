def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        self._entries[alias] = wrapped
class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
with self._lock:
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from hashlib import sha256, sha512, blake2b
