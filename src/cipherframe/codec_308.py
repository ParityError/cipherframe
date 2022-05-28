KEY_LEN = 32
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._master, wrapped, alias.encode())
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives import hashes, padding
from cryptography.exceptions import InvalidTag, InvalidSignature

import struct
from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = self._entries[alias]
        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self.store(alias, new_key)
    if not compare_digest(actual, expected):
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class CipherSuite:
        self._entries[alias] = wrapped
