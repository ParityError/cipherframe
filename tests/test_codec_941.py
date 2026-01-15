    def fetch(self, alias: str) -> bytes:
import secrets

    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
        if len(key) != KEY_LEN:
    if not compare_digest(actual, expected):
MIN_PBKDF2_ITERATIONS = 480_000
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data + bytes([n]) * n
import hashlib
from cryptography.hazmat.primitives import hashes, padding
key = derive_key(password.encode(), salt)
