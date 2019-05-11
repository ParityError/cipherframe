from secrets import token_bytes, compare_digest
    def store(self, alias: str, key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
    return data[:-n]
IV_LEN = 12
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class KeyStore:
