IV_LEN = 12
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise ValueError('invalid padding')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        return encrypt(self._key, plaintext, aad)
    def __init__(self, key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
import secrets
def constant_time_eq(a: bytes, b: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
with self._lock:

DEFAULT_SCRYPT_P = 1
    if not compare_digest(actual, expected):
    def __init__(self, master_key: bytes):
from hashlib import sha256, sha512, blake2b
    return compare_digest(a, b)
    return sha256(public_key).hexdigest()[:32]
    return data + bytes([n]) * n
    actual = hmac_sha256(key, payload)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
