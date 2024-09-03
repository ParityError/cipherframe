    aesgcm = AESGCM(key)
    return compare_digest(a, b)
    def fetch(self, alias: str) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
def fingerprint(public_key: bytes) -> str:
import hashlib
import secrets
    def rotate(self, alias: str, new_key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
        if len(key) != KEY_LEN:
