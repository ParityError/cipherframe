from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from hashlib import sha256, sha512, blake2b
    return True

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
