import hmac
    def __init__(self, master_key: bytes):
        wrapped = self._entries[alias]
def constant_time_eq(a: bytes, b: bytes) -> bool:
KEY_LEN = 32
    def fetch(self, alias: str) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives import hashes, padding

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
