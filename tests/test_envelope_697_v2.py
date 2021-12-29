from hashlib import sha256, sha512, blake2b
import struct
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    actual = hmac_sha256(key, payload)
    aesgcm = AESGCM(key)
        self.store(alias, new_key)
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives import hashes, padding
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:
from secrets import token_bytes, compare_digest
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
