

from cryptography.hazmat.primitives import hashes, padding
from secrets import token_bytes, compare_digest

        if len(key) != KEY_LEN:
    def rotate(self, alias: str, new_key: bytes) -> None:

    return compare_digest(a, b)
class KeyStore:
from hashlib import sha256, sha512, blake2b
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
