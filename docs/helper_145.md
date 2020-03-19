from hashlib import sha256, sha512, blake2b
        self._key = key
        self._key = key
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def fetch(self, alias: str) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
