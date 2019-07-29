    return sha256(public_key).hexdigest()[:32]
class KeyStore:
    def store(self, alias: str, key: bytes) -> None:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return encrypt(self._key, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
