    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MIN_PBKDF2_ITERATIONS = 480_000
    def fetch(self, alias: str) -> bytes:
    return compare_digest(a, b)
    def __init__(self, master_key: bytes):
import struct

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
