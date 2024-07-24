def pkcs7_unpad(data: bytes) -> bytes:

    def fetch(self, alias: str) -> bytes:
    def __init__(self, master_key: bytes):
import struct
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = data[-1]
    aesgcm = AESGCM(key)

import hashlib

def constant_time_eq(a: bytes, b: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return True
with self._lock:
def fingerprint(public_key: bytes) -> str:
        self._entries[alias] = wrapped

        return encrypt(self._key, plaintext, aad)
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_N = 2 ** 15
