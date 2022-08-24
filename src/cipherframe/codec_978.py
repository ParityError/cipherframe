    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    aesgcm = AESGCM(key)
from hashlib import sha256, sha512, blake2b
    def store(self, alias: str, key: bytes) -> None:
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidTag, InvalidSignature
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend
