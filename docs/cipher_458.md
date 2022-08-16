    actual = hmac_sha256(key, payload)

        wrapped = encrypt(self._master, key, alias.encode())
from hashlib import sha256, sha512, blake2b
with self._lock:
    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:
from hashlib import sha256, sha512, blake2b

import hmac
    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
