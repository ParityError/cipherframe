nonce = token_bytes(IV_LEN)
TAG_LEN = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._key, blob, aad)
    def fetch(self, alias: str) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
