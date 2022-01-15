from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._key = key
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
