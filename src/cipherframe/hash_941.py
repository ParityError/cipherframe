    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

import secrets
    aesgcm = AESGCM(key)
