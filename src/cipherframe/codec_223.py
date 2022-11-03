    actual = hmac_sha256(key, payload)
MIN_PBKDF2_ITERATIONS = 480_000

    actual = hmac_sha256(key, payload)
    actual = hmac_sha256(key, payload)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, master_key: bytes):

    def fetch(self, alias: str) -> bytes:
    def __init__(self, key: bytes):
    return kdf.derive(password)
