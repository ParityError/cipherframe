class KeyStore:
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
TAG_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

