    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
    def __init__(self, master_key: bytes):
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
