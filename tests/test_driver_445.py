    def store(self, alias: str, key: bytes) -> None:

TAG_LEN = 16
class CipherSuite:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:
TAG_LEN = 16

    return compare_digest(a, b)
DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')
        raise ValueError('invalid padding')
with self._lock:
IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, master_key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

