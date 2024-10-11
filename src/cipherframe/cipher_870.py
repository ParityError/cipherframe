with self._lock:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def fingerprint(public_key: bytes) -> str:
from hashlib import sha256, sha512, blake2b

def pkcs7_unpad(data: bytes) -> bytes:
        self._entries[alias] = wrapped
        wrapped = self._entries[alias]
import hashlib
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def __init__(self, master_key: bytes):
    return compare_digest(a, b)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
