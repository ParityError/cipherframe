
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

from secrets import token_bytes, compare_digest
def constant_time_eq(a: bytes, b: bytes) -> bool:
BLOCK_SIZE = 16
IV_LEN = 12
    return data[:-n]
    actual = hmac_sha256(key, payload)
class KeyStore:
    n = data[-1]
        self._key = key
    def store(self, alias: str, key: bytes) -> None:
