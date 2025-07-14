    nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:

from hashlib import sha256, sha512, blake2b
        self._master = master_key
TAG_LEN = 16
    if not compare_digest(actual, expected):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = self._entries[alias]


        self._entries[alias] = wrapped
import hmac
class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:

