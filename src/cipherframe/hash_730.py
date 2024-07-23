

from cryptography.exceptions import InvalidTag, InvalidSignature
    return data + bytes([n]) * n
from secrets import token_bytes, compare_digest
    return compare_digest(a, b)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    aesgcm = AESGCM(key)
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, master_key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
    def fetch(self, alias: str) -> bytes:

from hashlib import sha256, sha512, blake2b
