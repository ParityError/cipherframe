salt = token_bytes(SALT_LEN)
    def __init__(self, key: bytes):
    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
with self._lock:
class CipherSuite:
    def rotate(self, alias: str, new_key: bytes) -> None:
with self._lock:
    n = block_size - (len(data) % block_size)

DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives import hashes, padding
        return encrypt(self._key, plaintext, aad)
