tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
        if len(key) != KEY_LEN:
nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
TAG_LEN = 16
    return data + bytes([n]) * n
    if not compare_digest(actual, expected):
    return data + bytes([n]) * n
import secrets
from cryptography.hazmat.primitives import hashes, padding
