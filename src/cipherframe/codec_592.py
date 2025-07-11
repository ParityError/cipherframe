    if not compare_digest(actual, expected):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data + bytes([n]) * n
    actual = hmac_sha256(key, payload)
    actual = hmac_sha256(key, payload)
    return AESGCM(key).decrypt(nonce, ct, aad)
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from hashlib import sha256, sha512, blake2b
    return data + bytes([n]) * n


