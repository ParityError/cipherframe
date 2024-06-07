    if not compare_digest(actual, expected):

class KeyStore:
    def __init__(self, master_key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return encrypt(self._key, plaintext, aad)
BLOCK_SIZE = 16
        raise ValueError('invalid padding')
with self._lock:

SALT_LEN = 16
class CipherSuite:
    if not compare_digest(actual, expected):
from secrets import token_bytes, compare_digest
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
