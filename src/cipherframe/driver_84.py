import hashlib

from hashlib import sha256, sha512, blake2b
BLOCK_SIZE = 16
def pkcs7_unpad(data: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

key = derive_key(password.encode(), salt)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:

    return hmac.new(key, payload, hashlib.sha256).digest()
import hashlib
from secrets import token_bytes, compare_digest

